#!/usr/bin/env python3
"""Old scenes a reboot save can still start that move the story on (Claude, 2026-12-19).

The reboot (S195) and the old story share STORY_CHAPTER (V102) and STORY_ACT (V101). An old event that is not
retired on reboot saves (Prismfall::Reboot::RETIRED, Core 053) and whose page needs nothing of the old story will
run for a reboot player who talks to it or walks over it. If its script then sets the chapter or the act, or starts
the old Festival, the reboot's own chapter is skipped: the objective changes, the next chapter's pages go live, and
the road gates keyed to the chapter open. The Acts IV-V walk found five of these (Captain Rowe on the road into
Gloaming, the Last Gate and Sigrun's parapet in Wyrmrest, the Hierophant in the Basilica Close, the old Festival's
altar on the reboot's own Festival floor).

This reads the BUILT maps. A page is reachable when its condition has no old step variable (V121-V149), no switch
and no self switch (STORY_CHAPTER alone counts as reachable: the reboot moves it too). A write is live when no
`if` before it in the page tests old state (an old step variable or switch, also through a local such as
`step = $game_variables[138]`, an old choice key or map flag, the old Festival's own state).

Not seen: a write that sits in the ELSE of an old test (the old Festival's altar opens on `if $game_switches[160]`
and offers the old ceremony in the branches after it; that one was found by hand).

  CHAPTER  sets V101 / V102, or calls Prismfall::Festival.start      <- these break a reboot save: --strict fails on any
  STEPS    sets an old step variable (V121-V149) and nothing else     <- the reboot ignores these; listed as old scenes
                                                                         still playing for a reboot player (Gemini's)

    python3 -I tools/audit/reboot_moves.py            # both lists
    python3 -I tools/audit/reboot_moves.py --strict   # exit 1 if CHAPTER is not empty (tools/run_checks.sh)
"""
import collections
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
import rmarshal as M  # noqa: E402

OLD_TEST = re.compile(r'variables\[1[2-4]\d\]|switches\[\d+\]|pf_choice\(:ch|pf_chose\?\(:ch|pfm\?\(:|pfm_get\(:|'
                      r'Festival\.(?!start)|pf_cond\(|Trials\.active')
COND = re.compile(r'\s*(if|elsif|unless|case|while)\b')
CHAPTER = re.compile(r'\$game_variables\[(10[12])\]\s*=(?!=)|Prismfall::Festival\.start\b')
STEP = re.compile(r'\$game_variables\[(1[2-4]\d)\]\s*=(?!=)')


def retired(base_only=False):
    """map id => names left out of reboot saves: Core 053's RETIRED, plus Core 057's generated OLD_STORY."""
    src = open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '053_StoryReboot.rb'), encoding='utf-8').read()
    blk = src[src.find('RETIRED = {'):]
    blk = blk[:blk.find('\n    }')]
    blk = re.sub(r'#[^\n"]*\n', '\n', blk)
    out = collections.defaultdict(set)
    for m in re.finditer(r'^\s+(\d+) => \[(.*?)\]', blk, re.S | re.M):
        for n in re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(2)):
            out[int(m.group(1))].add(n.replace('\\"', '"'))
    more = os.path.join(ROOT, 'plugins', 'Prismfall Core', '057_RebootOldStory.rb')
    if not base_only and os.path.exists(more):
        for m in re.finditer(r'^\s+\[(\d+), "((?:[^"\\]|\\.)*)"\] => ', open(more, encoding='utf-8').read(), re.M):
            out[int(m.group(1))].add(m.group(2).replace('\\"', '"').replace('\\\\', '\\'))
    return out


def lines_of(pg):
    for c in pg.list:
        if c.code in (355, 655):
            for ln in str(c.parameters[0]).split('\n'): yield ln.strip()
        elif c.code == 111:
            p = c.parameters
            if p[0] == 1 and 121 <= p[1] <= 149: yield 'if $game_variables[%d]' % p[1]
            elif p[0] == 0: yield 'if $game_switches[%d]' % p[1]
            elif p[0] == 12: yield 'if ' + str(p[1])
            else: yield 'if (other)'
        elif c.code == 122:
            for v in range(c.parameters[0], c.parameters[1] + 1): yield '$game_variables[%d] = (set)' % v


def scan(base_only=False):
    ret = retired(base_only)
    chapter, steps = [], []
    for f in sorted(glob.glob(os.path.join(ROOT, 'maps_out', 'Data', 'Map[0-9][0-9][0-9].rxdata'))):
        mid = int(os.path.basename(f)[3:6])
        m = M.load_file(f)
        for ev in m.events.values():
            nm = ev.name or ''
            if nm.startswith('RB ') or nm in ret[mid]: continue
            for i, pg in enumerate(ev.pages):
                c = pg.condition
                if c.switch1_valid or c.switch2_valid or c.self_switch_valid: continue
                if c.variable_valid and 121 <= c.variable_id <= 149 and c.variable_value > 0: continue
                cond = 'STORY_CHAPTER >= %d' % c.variable_value if (c.variable_valid and c.variable_id == 102) else \
                    ('V%d >= %d' % (c.variable_id, c.variable_value) if c.variable_valid else 'always')
                guarded = False
                hit_ch = hit_st = None
                local = set()              # step = $game_variables[138].to_i ... if step == 12
                for ln in lines_of(pg):
                    al = re.match(r'(\w+)\s*=\s*\$game_variables\[1[2-4]\d\]', ln)
                    if al: local.add(al.group(1)); continue
                    if COND.match(ln) and (OLD_TEST.search(ln) or any(re.search(r'\b%s\b' % n, ln) for n in local)): guarded = True
                    if guarded: break
                    mm = CHAPTER.search(ln)
                    if mm and not hit_ch:
                        # "V102 = 20 if V102 < 20" under a page that already needs chapter 20 changes nothing
                        tgt = re.search(r'=\s*(\d+)', ln[mm.start():])
                        if mm.group(1) == '102' and tgt and c.variable_valid and c.variable_id == 102 and \
                                c.variable_value >= int(tgt.group(1)): continue
                        hit_ch = ln[:100]
                    if STEP.search(ln) and not hit_st: hit_st = ln[:100]
                row = (mid, ev.x, ev.y, nm, i + 1, {0: 'talk', 1: 'touch', 2: 'touch', 3: 'autorun', 4: 'parallel'}[pg.trigger], cond)
                if hit_ch: chapter.append(row + (hit_ch,))
                elif hit_st: steps.append(row + (hit_st,))
    return chapter, steps


def main():
    chapter, steps = scan()
    print('== CHAPTER (%d): old scenes a reboot save can start that set the chapter or the act, or start the old Festival' % len(chapter))
    for r in chapter: print('   %d (%d,%d) "%s" page %d, %s, %s: %s' % r)
    if '--strict' not in sys.argv:
        print('== STEPS (%d): old scenes a reboot save can start that move only the old story\'s steps' % len(steps))
        for r in steps: print('   %d (%d,%d) "%s" page %d, %s, %s: %s' % r)
    if '--strict' in sys.argv and chapter: sys.exit(1)


if __name__ == '__main__':
    main()
