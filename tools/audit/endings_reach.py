#!/usr/bin/env python3
"""Who can reach what: every combination of the Acts I-III choices, read from the live tables (Claude, 2026-12-26).

The endings proposals (design/WHO_YOU_BECOME.md, gemini_recommends/2026-12-26_v7-multi-ending-and-ruin-architecture)
hang endings on three live modules. This reads their tables straight out of the Ruby, so the numbers can't drift from the game:

    plugins/Prismfall Core/085_WhoYouBecome.rb    Beliefs::WEIGHTS, lead (ties: who you were before the throne, then the latest thing you did)
    plugins/Prismfall Core/052_RebootTallies.rb   plates_lost, turned_out, ignition?
    plugins/Prismfall Core/079_TippingPoint.rb    TIP, FAVOUR, STORY, the five offers

and enumerates every history a save can hold (52,488 of the eleven story choices; Vex's offers are counted, not enumerated).
The twelfth question (:ch18_fire, 2026-12-31) is about the other eleven, so it is counted after them: who you are when you sit down by the
fire, and who you are when you've answered.
`:reid_returns` is only on saves from before 2026-12-27, when covering for Reid saved Frostwick and the Plate and the choice was
never asked; no new save can hold it (`possible`).

    python3 -I tools/audit/endings_reach.py            the report
    python3 -I tools/audit/endings_reach.py --player   the same questions for somebody who has a character (below)
    python3 -I tools/audit/endings_reach.py --check    exit 1 if a table can't be read or an ending can't be reached

Nothing here reads the player's Pokemon, because nothing in those modules does.
"""
import ast
import collections
import itertools
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CORE = os.path.join(ROOT, 'plugins', 'Prismfall Core')
BELIEFS = ['people', 'sums', 'land']
FIRE = 'ch18_fire'


def ruby_literal(text):
    """A Ruby hash/array literal of symbols, strings and numbers -> the Python value."""
    text = re.sub(r'#[^\n]*', '', text)
    text = re.sub(r':([a-zA-Z_][a-zA-Z0-9_]*)', r"'\1'", text)
    text = text.replace('=>', ':').replace('.freeze', '')
    return ast.literal_eval(text.strip())


def block(src, name, open_ch, close_ch):
    """The literal assigned to NAME in src: from its first bracket to the matching one."""
    m = re.search(r'\b%s\s*=\s*' % re.escape(name), src)
    if not m:
        raise SystemExit('endings_reach: %s not found' % name)
    i = src.index(open_ch, m.end())
    depth = 0
    for j in range(i, len(src)):
        if src[j] == open_ch:
            depth += 1
        elif src[j] == close_ch:
            depth -= 1
            if depth == 0:
                return src[i:j + 1]
    raise SystemExit('endings_reach: %s is not closed' % name)


def number(src, name):
    m = re.search(r'\b%s\s*=\s*(\d+)' % re.escape(name), src)
    if not m:
        raise SystemExit('endings_reach: %s not found' % name)
    return int(m.group(1))


def load():
    b = open(os.path.join(CORE, '085_WhoYouBecome.rb'), encoding='utf-8').read()
    t = open(os.path.join(CORE, '052_RebootTallies.rb'), encoding='utf-8').read()
    p = open(os.path.join(CORE, '079_TippingPoint.rb'), encoding='utf-8').read()
    story = {}
    for k, v, w in re.findall(r'\[:(\w+),\s*:(\w+)\]\s*=>\s*(\d+)', block(p, 'STORY', '{', '}')):
        story[(k, v)] = int(w)
    weights = ruby_literal(block(b, 'WEIGHTS', '{', '}'))
    switch = re.search(r'^\s*FIRE_TURNS\s*=\s*(true|false)\b', b, flags=re.M)
    if not switch:
        raise SystemExit('endings_reach: FIRE_TURNS not found')
    return {
        'fire': weights.pop(FIRE), 'fire_turns': switch.group(1) == 'true', 'weights': weights,
        'always': ruby_literal(block(t, 'PLATES_ALWAYS', '[', ']')),
        'on': ruby_literal(block(t, 'PLATES_ON', '{', '}')),
        'unless': ruby_literal(block(t, 'PLATES_UNLESS', '{', '}')),
        'turn_out': ruby_literal(block(t, 'TURN_OUT', '{', '}')),
        'ignition_at': number(t, 'IGNITION_AT'),
        'tip': number(p, 'TIP'), 'favour': number(p, 'FAVOUR'), 'story': story,
        'offers': len(re.findall(r'^\s*:vex_\w+\s*=>\s*\{\s*:chapter', p, flags=re.M)),
    }


def possible(c):
    """A new save can hold it (story_reboot_ch10.py, 052)"""
    return c['ch10_mila_split'] != 'reid_returns'


def score(D, c, keys):
    s = {b: 0 for b in BELIEFS}
    for k in keys:
        for b, n in D['weights'][k][c[k]].items():
            s[b] += n
    return s


def lead(D, c):
    W = D['weights']
    keys = list(W)
    s = score(D, c, keys)
    top = max(s.values())
    level = [b for b in BELIEFS if s[b] == top]
    if len(level) == 1:
        return level[0], s
    was = score(D, c, keys[:-1])                    # who you were when you walked in
    level = [b for b in level if was[b] == max(was[x] for x in level)]
    if len(level) == 1:
        return level[0], s
    for k in reversed(keys[:-1]):
        said = {b: n for b, n in W[k][c[k]].items() if b in level}
        if len(said) == 1:
            return max(said, key=said.get), s
    return level[0], s


def after_fire(D, c, said):
    """who you are once you've answered the fire with `said`: two more on that one, and level goes to who you were when you sat down"""
    was, s = lead(D, c)
    if not D['fire_turns']: return was                    # recognition only (Core 085, FIRE_TURNS)
    s = dict(s)
    for b, n in D['fire'][said].items(): s[b] += n
    top = [b for b in BELIEFS if s[b] == max(s.values())]
    if len(top) == 1: return top[0]
    if was in top: return was
    raise SystemExit('endings_reach: level after the fire, and neither is who you were: %s' % c)


def fire(D):
    """{'own': stays, 'back': pushing back towards the next one turns you, 'close': ahead by 0 or 1, 'after': {belief: branches}, 'all': histories}"""
    keys, out = list(D['weights']), {'own': 0, 'back': 0, 'close': 0, 'all': 0, 'after': collections.Counter()}
    for vals in itertools.product(*[list(D['weights'][k]) for k in keys]):
        c = dict(zip(keys, vals))
        if not possible(c) or (not turned_out(D, c) and plates_lost(D, c) >= D['ignition_at']): continue
        who, s = lead(D, c)
        then = {b: after_fire(D, c, b) for b in BELIEFS}
        second = max((b for b in BELIEFS if b != who), key=s.get)
        out['all'] += 1
        out['own'] += then[who] == who
        out['back'] += then[second] != who
        out['close'] += s[who] - s[second] < 2
        out['after'].update(then.values())
    return out


def plates_lost(D, c):
    n = len(D['always'])
    n += sum(1 for _p, (k, v) in D['on'].items() if c.get(k) == v)
    n += sum(1 for _p, (k, v) in D['unless'].items() if c.get(k) != v)
    return n


def turned_out(D, c):
    return [who for who, (k, vals) in D['turn_out'].items() if c.get(k) in vals]


def story_weight(D, c):
    return sum(w for (k, v), w in D['story'].items() if c.get(k) == v)


# Every share in the report counts each answer as equally likely, which nobody playing does. So: somebody who answers one belief's way
# most of the time, and anyhow the rest of it. MOSTLY 0.5 is half of their answers on purpose and the other half at random (two thirds of
# their answers come out that belief's way). Two questions have no answer for the land and one has none for people; those are always at random.
MOSTLY = (0.3, 0.5, 0.7, 0.9)


def histories(D):
    keys = list(D['weights'])
    for vals in itertools.product(*[[v for v in D['weights'][k] if possible({'ch10_mila_split': v})] for k in keys]):
        yield dict(zip(keys, vals))


def in_character(D, belief, mostly):
    """a chance for every history, for somebody like that"""
    W = D['weights']
    odds = {}
    for k in W:
        said = [v for v in W[k] if possible({'ch10_mila_split': v})]
        mine = [v for v in said if belief in W[k][v]]
        for v in said:
            odds[(k, v)] = (mostly * (v in mine) / len(mine) + (1 - mostly) / len(said)) if mine else 1.0 / len(said)

    def chance(c):
        p = 1.0
        for kv in c.items(): p *= odds[kv]
        return p
    return chance


def characters(D):
    """{(belief, mostly): (ends as who they are when they sit down by the fire, and after it)} in percent, for somebody like that who answers the fire the same way"""
    keys, out = list(D['weights']), {}
    alive = [(c, lead(D, c)[0]) for c in histories(D) if turned_out(D, c) or plates_lost(D, c) < D['ignition_at']]
    then = [(c, who, {f: after_fire(D, c, f) for f in BELIEFS}) for c, who in alive]
    for b in BELIEFS:
        for m in MOSTLY:
            chance, said = in_character(D, b, m), {f: m * (f == b) + (1 - m) / 3 for f in BELIEFS}
            t = own = after = 0
            for c, who, now in then:
                p = chance(c)
                t += p
                own += p * (who == b)
                after += p * sum(said[f] * (now[f] == b) for f in BELIEFS)
            out[b, m] = (100 * own / t, 100 * after / t)
    return out


def player(D):
    keys = list(D['weights'])
    rows = []
    C = characters(D)
    for c in histories(D):
        out = turned_out(D, c)
        if not out and plates_lost(D, c) >= D['ignition_at']: continue
        early = score(D, c, keys[:3])
        by8 = score(D, c, keys[:5])
        rows.append((c, lead(D, c)[0], not out, early['sums'] >= 3, by8['land'] + by8['people'] >= 5))
    print('endings_reach: somebody who answers one way on purpose this often, and anyhow otherwise (of the stories that get past Chapter 16)')
    print('  %-8s %-8s %-26s %-26s %-16s %s' % ('belief', 'mostly', 'who they are, end', 'and nobody turned out', "Route II's gate", "Route III's gate (before the sightings)"))
    for b in BELIEFS:
        for m in MOSTLY:
            chance = in_character(D, b, m)
            t = collections.Counter()
            for c, who, alone, two, three in rows:
                p = chance(c)
                t['all'] += p
                t['own'] += p * (who == b)
                t['alone'] += p * (who == b and alone)
                t['two'] += p * two
                t['three'] += p * three
            pc = lambda n, d: '%.0f%%' % (100 * n / d)
            print('  %-8s %-8s %-26s %-26s %-16s %s' % (b, '%d%%' % (100 * m), '%.0f%% (at the fire: %.0f%%)' % (C[b, m][1], C[b, m][0]), pc(t['alone'], t['own']) + ' of those', pc(t['two'], t['all']), pc(t['three'], t['all'])))
    print('  one answer changed and nothing else: how often that makes you somebody else')
    know = {tuple(c.values()): who for c, who, *_rest in rows}
    for i, k in enumerate(keys):
        turned = sum(1 for vals, who in know.items() if any(know.get(vals[:i] + (v,) + vals[i + 1:], who) != who for v in D['weights'][k]))
        print('    %-20s %.0f%%' % (k, 100.0 * turned / len(know)))
    return 0


def main(argv):
    D = load()
    if '--player' in argv: return player(D)
    W = D['weights']
    keys = list(W)
    throne = keys[-1]
    throne_belief = {v: max(by, key=by.get) for v, by in W[throne].items()}
    total = ignition = 0
    by_lead = collections.Counter()
    nobody = collections.Counter()
    two_plus = collections.Counter()
    margin = collections.Counter()
    weights = collections.Counter()
    same_as_throne = throne_flips = throne_picks_all = 0
    for vals in itertools.product(*[list(W[k]) for k in keys]):
        c = dict(zip(keys, vals))
        if not possible(c):
            continue
        total += 1
        weights[story_weight(D, c)] += 1
        out = turned_out(D, c)
        if not out and plates_lost(D, c) >= D['ignition_at']:
            ignition += 1
            continue
        who, s = lead(D, c)
        by_lead[who] += 1
        srt = sorted(s.values())
        margin[srt[2] - srt[1]] += 1
        if not out:
            nobody[who] += 1
        if len(out) >= 2:
            two_plus[who] += 1
        same_as_throne += (who == throne_belief[c[throne]])
        others = [lead(D, dict(c, **{throne: v}))[0] for v in W[throne] if v != c[throne]]
        throne_flips += any(o != who for o in others)
        throne_picks_all += (len(set(others + [who])) == len(BELIEFS))
    alive = sum(by_lead.values())
    pc = lambda n, d: '%.1f%%' % (100.0 * n / d)
    print('endings_reach: %d histories of the %d story choices (%s)' % (total, len(keys), ', '.join(k for k in keys)))
    print('  the Premature Ignition game over (nobody turns out, %d+ Plates lost): %d (%s)' % (D['ignition_at'], ignition, pc(ignition, total)))
    print('  who you became, of the %d that go on: %s' % (alive, ', '.join('%s %s' % (b, pc(by_lead[b], alive)) for b in BELIEFS)))
    print('  the lead is ahead by 0 or 1 point in %s of them' % pc(margin[0] + margin[1], alive))
    print('  the throne (%s):' % throne)
    print('    the lead is the belief of your throne answer in %s' % pc(same_as_throne, alive))
    print('    a different throne answer, nothing else changed, changes the lead in %s' % pc(throne_flips, alive))
    print('    the throne alone can make you any of the three in %s' % pc(throne_picks_all, alive))
    F = fire(D)
    print('  the fire (%s): owning it leaves you who you were in %s; pushing back towards the next one makes you that in %s, and %s were ahead by 0 or 1' % (
        FIRE, pc(F['own'], F['all']), pc(F['back'], F['all']), pc(F['close'], F['all'])))
    print('    who you are after it, each answer as likely as the next: %s' % ', '.join('%s %s' % (b, pc(F['after'][b], 3 * F['all'])) for b in BELIEFS))
    print('  nobody turned out and you still got past Chapter 16: %d (%s); %s' % (
        sum(nobody.values()), pc(sum(nobody.values()), alive), ', '.join('%s %d' % (b, nobody[b]) for b in BELIEFS)))
    print('  two or more turned out: %s' % pc(sum(two_plus.values()), alive))
    top = max(weights)
    print('  the tipping point: TIP %d, each of Vex\'s %d offers weighs %d, the story\'s own choices weigh %d at most' % (
        D['tip'], D['offers'], D['favour'], top))
    for w in sorted(weights):
        need = max(0, -(-(D['tip'] - w) // D['favour']))
        print('    story weight %d (%s of histories): needs %d offer(s)%s' % (
            w, pc(weights[w], total), need, '' if need <= D['offers'] else '  UNREACHABLE'))
    if '--check' in argv:
        bad = []
        if F['own'] != F['all'] or F['back'] != (F['close'] if D['fire_turns'] else 0):
            bad.append('the fire turns somebody it should not, or leaves somebody who was close')
        if min(by_lead[b] for b in BELIEFS) == 0:
            bad.append('a belief no history leads to')
        if not sum(nobody.values()):
            bad.append('nobody-turned-out can never get past Chapter 16')
        if D['tip'] - top > D['offers'] * D['favour']:
            bad.append('the tipping point cannot be reached')
        if bad:
            print('endings_reach: FAIL: ' + '; '.join(bad))
            return 1
        print('endings_reach: ok')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
