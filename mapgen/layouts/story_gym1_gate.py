"""Gym 1 cannot be walked past (2026-12-09).

The 2026-12-07 reboot made Kaito's Accord Proving Ring (map 111, Ferrow's Landing) the first gym. Nothing checked
for his seal: the Accord guards on the Ferrymen's Mile (520) open the coast road to Saltmere as soon as Chapter 2
starts, so a player could leave with no badge and be one behind on every level cap and HM gate.

This layer lays one page over each of Gemini's five events on 520, by name, tagged, without touching the layout:

  "Accord barrier 1".."4" (2,72..75, the gap in the west hedge)   from Chapter 2 the barrier is gone, as before, but
      stepping into the gap without the Promise Seal turns the guard round, two spoken lines, and one step back.
  "Accord guard" (6,71)   talked to without the seal he says the same; with it, his own send-off lines (read from the
      spec at run time, so a rewrite of them is picked up).

The check is `Prismfall.has_badge?(1)`: Kaito is gym 1 in Prismfall::GYMS, and tools/check_script_trainers.py reads
the same table. The lines are functional; Gemini is welcome to rewrite them (edit STOP below, not the spec).

Re-runnable (tools/rerun_story_layers.sh). Check in the engine:
    GO_KEYS=check_gym1_gate ... --capture tools/harness/visual/gameovers/010_GameOverClips.rb
"""
import glob, os, sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'gym1_gate'
MID = 520
SPEC = os.path.basename(glob.glob(os.path.join(SL.HERE, 'specs', '%d_*.yaml' % MID))[0])
OPEN_FROM = {'var': ['STORY_CHAPTER', 2]}
NO_SEAL = '!Prismfall.has_badge?(1)'
STOP = ["Accord Guard: Hold. That Badge Case is empty.",
        "Accord Guard: Challengers pass with a seal in it. Warden Kaito's ring is back in the Landing, down the east lane."]
BACK = {'move': {'who': 'player', 'route': ['dir_fix_on', 'backward', 'dir_fix_off'], 'wait': True}}
BARRIERS = ['Accord barrier %d' % n for n in (1, 2, 3, 4)]
GUARD = 'Accord guard'


def guard_page():
    """The guard's own Chapter 2 page, with the no-seal lines in front of it."""
    doc = next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', SPEC), encoding='utf-8'))
               if d and d.get('id') == MID)
    ev = next(e for e in doc['events'] if e.get('name') == GUARD)
    own = [p for p in ev['pages'] if p.get('story') != TAG and p.get('cond') == OPEN_FROM]
    if not own:
        raise SystemExit('story_gym1_gate: %r has no page for %r any more; read the event and update this layer' % (GUARD, OPEN_FROM))
    src = own[-1]
    page = {k: v for k, v in src.items() if k not in ('commands', 'story')}
    page['commands'] = [{'if': NO_SEAL, 'then': list(STOP), 'else': list(src.get('commands') or [])}]
    return page


def main():
    gate = {'cond': OPEN_FROM, 'trigger': 'touch', 'through': True, 'move': 'fixed',
            'commands': [{'if': NO_SEAL, 'then': [{'script': 'pfm_face("%s", :player)' % GUARD}] + STOP + [BACK]}]}
    pages = {name: [gate] for name in BARRIERS}
    pages[GUARD] = [guard_page()]
    n = SL.patch(SPEC, MID, [], pages, TAG)
    print('map %d: the coast road asks for the Promise Seal (%d events on the map, 5 with a %s page)' % (MID, n, TAG))


if __name__ == '__main__':
    main()
