#!/usr/bin/env python3
"""story_fixes: faults the chapter walks found in events other layouts write, where the fault stops the game. A STORY
LAYER (storylayer.py): only the named events' pages change; everything else in the spec stays byte for byte. Re-run
after any layout that regenerates these specs (tools/rerun_story_layers.sh does).

  PARALLEL EVENTS THAT WAIT INSIDE A SCRIPT (391, 392, 452, 471, 473).
      The Ch15 walk entered Gym 14's Living Nave (391) and the game closed with "stack level too deep": the parallel
      event "Living Nave Pew Sync" calls pbWait inside its Script command. pbWait keeps the map updating while it
      waits, the map updates every event, the event's interpreter is still on the same command, so the script runs
      again, and waits again, without end. (And pbWait counts SECONDS in Essentials v21.1: pbWait(20) is twenty
      seconds with the player's controls held, not twenty frames.) The same shape is in four more of the gyms' clock
      and sync events. Here every pbWait line leaves those scripts and one Wait command follows the script instead,
      which is what a parallel event's poll should be: the interpreter sleeps, the player keeps control. The scripts
      are otherwise untouched. (Base Fixes 006 also stops an interpreter re-entering itself, for the next one.)

  WHOLE-NUMBER pbWait IN AN ACTION EVENT (209 the Fossil Technician, 756 the Horse-Fair Steward).
      pbWait(18) and pbWait(12) were written as frames; v21.1 reads seconds, so reviving a fossil froze the game for
      eighteen seconds and the Horse-Fair's fade held a black screen for twelve. They are the frames they meant
      (n / 20 of a second) now.

    python3 -I mapgen/layouts/story_fixes.py"""
import copy, glob, os, re, sys
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'fixes'
# (map, event name, the Wait that follows the script, in the Wait command's units: 20 = one second)
PARALLEL_WAITS = [
    (391, 'Living Nave Pew Sync', 4),
    (392, 'Dead Nave Twin Sync', 4),
    (452, 'Midnight Ballroom Clock', 1),
    (471, 'Magma Tide Clock (471)', 1),
    (473, 'Magma Tide Clock (473)', 1),
]
# (map, event name): whole-number pbWait(n), frames meant, becomes pbWait(n / 20.0) seconds
FRAME_WAITS = [(209, 'Fossil Technician'), (756, 'Kingsmead Horse-Fair Steward')]
WHOLE = re.compile(r'pbWait\((\d+)\)')
PBWAIT = re.compile(r'^[ \t]*pbWait\([^()\n]*\)[ \t]*\n?', re.M)


def spec_of(mid):
    f = glob.glob(os.path.join(SL.HERE, 'specs', '%d_*.yaml' % mid))
    if len(f) != 1: raise SystemExit('story_fixes: %d spec files for map %d' % (len(f), mid))
    return os.path.basename(f[0])


def without_waits(fname, mid, name, wait):
    """the event's pages with pbWait taken out of every parallel page's scripts and a Wait after each such script;
    None if there is nothing to take out"""
    for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', fname), encoding='utf-8')):
        if not d or d.get('id') != mid: continue
        e = next((e for e in d.get('events') or [] if e.get('name') == name), None)
        if e is None: raise SystemExit('story_fixes: no %r on map %d' % (name, mid))
        pages, hit = [], False
        for p in e['pages']:
            p = {k: v for k, v in copy.deepcopy(p).items() if k != 'story'}
            if p.get('trigger') == 'parallel':
                out = []
                for c in p.get('commands') or []:
                    if isinstance(c, dict) and isinstance(c.get('script'), str) and PBWAIT.search(c['script']):
                        out += [dict(c, script=PBWAIT.sub('', c['script'])), {'wait': wait}]
                        hit = True
                    else:
                        out.append(c)
                p['commands'] = out
            pages.append(p)
        return pages if hit else None
    raise SystemExit('story_fixes: no map %d in %s' % (mid, fname))


def _seconds(cmds, hits):
    out = []
    for c in cmds or []:
        if isinstance(c, dict):
            c = dict(c)
            if isinstance(c.get('script'), str) and WHOLE.search(c['script']):
                c['script'] = WHOLE.sub(lambda m: 'pbWait(%s)' % ('%.2f' % (int(m.group(1)) / 20.0)).rstrip('0').rstrip('.'), c['script'])
                hits.append(1)
            for k in ('then', 'else'):
                if k in c: c[k] = _seconds(c[k], hits)
            if 'branches' in c: c['branches'] = [_seconds(b, hits) for b in c['branches']]
        out.append(c)
    return out


def frames_as_seconds(fname, mid, name):
    for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', fname), encoding='utf-8')):
        if not d or d.get('id') != mid: continue
        e = next((e for e in d.get('events') or [] if e.get('name') == name), None)
        if e is None: raise SystemExit('story_fixes: no %r on map %d' % (name, mid))
        hits, pages = [], []
        for p in e['pages']:
            p = {k: v for k, v in copy.deepcopy(p).items() if k != 'story'}
            p['commands'] = _seconds(p.get('commands'), hits)
            pages.append(p)
        return pages if hits else None
    raise SystemExit('story_fixes: no map %d in %s' % (mid, fname))


def main():
    for mid, name, wait in PARALLEL_WAITS:
        fname = spec_of(mid)
        pages = without_waits(fname, mid, name, wait)
        n = SL.set_pages(fname, mid, name, pages, TAG) if pages else 0
        print('map %d: %-26s %d changed (pbWait out of the parallel script, Wait %d after it)' % (mid, name, n, wait))
    for mid, name in FRAME_WAITS:
        fname = spec_of(mid)
        pages = frames_as_seconds(fname, mid, name)
        n = SL.set_pages(fname, mid, name, pages, TAG) if pages else 0
        print('map %d: %-26s %d changed (whole-number pbWait: frames, as seconds)' % (mid, name, n))


if __name__ == '__main__':
    main()
