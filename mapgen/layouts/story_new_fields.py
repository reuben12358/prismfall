"""The map side of the fields added 2026-12-09 (Reuben: "make sure the trainers are also updated for the fields").

A map's default field (design/FIELD_DEFAULTS.yaml) only reaches a battle that sets no field of its own, and several
of Gemini's trainer events set one. This layer changes those rules, and which team is fought, on four maps, by the
trainer each event names, without touching the layouts. The teams are tools/trainer_field_sets.py.

  864 Wyrmscar Rift             Riders Hjal & Ama and the Rift-Guard said `field :CAVE`. The Rift is DEEP_EARTH now.
  886 Sovereign's Ascent Summit Tansy and Riders Hjal & Ama said `field :MOUNTAIN`. At night the summit is the
                                STARLIGHT arena, so the rule asks the clock; and the Riders bring their second team
                                (version 1): version 0 is the one they fight with down in the Rift.
  742 Mirror Mere               Lowell and Ondine bring their second teams (version 1), built for the MIRROR_ARENA.
                                Version 0 of each is fought somewhere else (the Sump Docks, the Drownings).
  699 Meridian Black Site       two researchers in the south atrium, so the GLITCH field has somebody on it. The map
                                had no battle of any kind. Their lines are functional; Gemini is welcome to rewrite
                                them (edit RESEARCHERS below, not the spec).

Re-runnable (tools/rerun_story_layers.sh); a second run changes nothing. If one of the trainers it looks for is gone
from a map, it stops and says which, so a layout change is noticed and not silently dropped.
"""
import glob
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'new_fields'
NIGHT_SKY = 'setBattleRule("field", (defined?(FieldEffects) && FieldEffects.night?) ? :STARLIGHT : :MOUNTAIN)'

# map id -> {(trainer type, name): {'rules': [...], 'version': n}}
RETUNE = {
    864: {('COOLCOUPLE', 'Hjal & Ama'):    {'rules': ['setBattleRule("field", :DEEP_EARTH)']},
          ('ASHKAAR_SOLDIER_M', 'Soldier'): {'rules': ['setBattleRule("field", :DEEP_EARTH)']}},
    886: {('COOLCOUPLE', 'Hjal & Ama'): {'rules': [NIGHT_SKY], 'version': 1},
          ('LAMP_RUNNER', 'Tansy'):     {'rules': [NIGHT_SKY]}},
    742: {('FISHERMAN', 'Lowell'): {'version': 1},
          ('SWIMMER_F', 'Ondine'): {'version': 1}},
}

RESEARCHERS = [
    {'type': 'trainer', 'name': 'Researcher Halloway', 'at': [33, 44], 'sprite': 'trainer_SCIENTIST', 'dir': 'left',
     'sight': 3, 'trainer': ['SCIENTIST', 'Halloway'],
     'intro': "Halloway: You aren't on the manifest, yet the Lattice filed your defeat by old-rule math. Let's test it!",
     'after': "Halloway: Every single prediction snapped. Don't log this—the Directorate hates when the room loses."},
    {'type': 'trainer', 'name': 'Technician Fuse', 'at': [22, 41], 'sprite': 'trainer_SUPERNERD', 'dir': 'right',
     'sight': 3, 'trainer': ['SUPERNERD', 'Fuse'],
     'intro': "Fuse: Mind the Lattice! Old rules here—my fire hits Special, Ghost misses Psychic, and Fairy reads blank!",
     'after': "Fuse: Ha! Broke the sensor wall clean! Told Halloway that old compiler couldn't read a live trainer."},
]


def spec_of(mid):
    found = glob.glob(os.path.join(SL.HERE, 'specs', '%d_*.yaml' % mid))
    if not found:
        raise SystemExit('story_new_fields: no spec for map %d' % mid)
    return os.path.basename(found[0])


def retune(mid, changes):
    """Sets the battle rules and the trainer version of the `type: trainer` events that name these trainers.
    Returns how many events it changed (0 on a second run)."""
    path = os.path.join(SL.HERE, 'specs', spec_of(mid))
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid:
            continue
        evs = doc.get('events') or []
        seen, changed = set(), 0
        for e in evs:
            tr = e.get('trainer')
            if e.get('type') != 'trainer' or not tr or (tr[0], tr[1]) not in changes:
                continue
            want = changes[(tr[0], tr[1])]
            seen.add((tr[0], tr[1]))
            before = (list(tr), list(e.get('rules') or []), e.get('field'))
            if 'version' in want:
                e['trainer'] = [tr[0], tr[1], want['version']]
            if 'rules' in want:
                e['rules'] = list(want['rules'])
                e.pop('field', None)
            if before != (list(e['trainer']), list(e.get('rules') or []), e.get('field')):
                changed += 1
        gone = [k for k in changes if k not in seen]
        if gone:
            raise SystemExit('story_new_fields: map %d no longer has a trainer event for %s; read the map and update '
                             'this layer' % (mid, ', '.join('%s %s' % k for k in gone)))
        if changed:
            lines = chunk.split('\n')
            k = max(n for n, l in enumerate(lines) if l.startswith('events:'))
            chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
            open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return changed
    raise SystemExit('story_new_fields: no map %d in %s' % (mid, path))


def main():
    for mid, changes in sorted(RETUNE.items()):
        n = retune(mid, changes)
        print('map %d: %d trainer event(s) retuned (%s)' % (mid, n, ', '.join('%s %s' % k for k in changes)))
    n = SL.patch(spec_of(699), 699, RESEARCHERS, None, TAG)
    print('map 699: two researchers in the south atrium (%d events on the map)' % n)


if __name__ == '__main__':
    main()
