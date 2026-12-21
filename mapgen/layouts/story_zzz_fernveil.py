#!/usr/bin/env python3
"""Fernveil's questline on the maps (plugins/Prismfall Trials/127_Quests_Fernveil.rb; Claude, 2026-12-20).

Gemini's village (layouts/fernveil_hub.py) places the ninjas with their own lines; this layer routes four of them
through the Trials talk rows (159_Talk_Fernveil.rb) and keeps Gemini's lines for when no row runs:
  * Master Renzo -> :FV_RENZO (Part I, the Academy test; Part III, the stolen scroll)
  * Kunoichi Mei -> :FV_MEI (Part II, the scouts at the Lantern Gate)
  * Illusionist Ren -> :FV_REN (Part IV, the copies)
  * Chief Haru: his welcome first (pfm :fv_welcomed, Gemini's), then :FV_HARU (Parts III-V)
The academy facts Ren's copies quiz you on are recorded when the test starts and when the gate fight is won (no longer on
every talk). Part III's chase adds one event to each of Ebbmouth (160), the Whalebone Road (712) and Rimeholt's
Thane's Harbour (300); each shows only on its quest step (a "Condition:" comment, Trials 010). The cells come from
tools/audit/hub_spots.py's picker: open on every chapter's reboot save, off every choke point, clear of events.

    python3 -I layouts/story_zzz_fernveil.py && python3 -I build.py 160 300 530 712 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import S, page, ev

TAG = 'fernveil'


def say(line):
    return 'pbMessage(_INTL("%s"))' % line


RENZO = S('pf_trial_talk(:FV_RENZO)')

MEI = S('if pf_trial_ready?(:FV_MEI)\n'
        '  pf_trial_talk(:FV_MEI)\n'
        'elsif $player && $player.badge_count >= 5\n'
        '  ' + say("Kunoichi Mei: Pass Master Renzo's test first. I don't take anyone to a gate fight without a Leaf Ribbon.") + '\n'
        'else\n'
        '  ' + say("Kunoichi Mei: Earn five Badges and come back to this courtyard. I'll have a real canopy mission ready for the two of us.") + '\n'
        'end')

REN = S('if pf_trial_ready?(:FV_REN)\n'
        '  pf_trial_talk(:FV_REN)\n'
        'elsif $player && $player.badge_count >= 13\n'
        '  ' + say("Illusionist Ren: Five shadows, one truth—every copy I cast lies about your own road. Chief Haru decides who I test.") + '\n'
        'else\n'
        '  ' + say("Illusionist Ren: Patience, traveller. Four lies and one honest memory take thirteen Badges to read cleanly.") + '\n'
        'end')

HARU = S('if !pfm?(:fv_welcomed)\n'
         '  pfm_set(:fv_welcomed)\n'
         '  ' + say("Chief Haru: You read all five leaf-marks without losing the trail. Welcome to Fernveil, the village hidden beneath Gossamer\'s canopy.") + '\n'
         '  ' + say("Chief Haru: The Job Board, Hollow-Oak Bank, Fern Press, Twin Stall, and our Healing Lodge are open to you from this hour—and your Flying Pokémon will remember this clearing.") + '\n'
         'else\n'
         '  pf_trial_talk(:FV_HARU)\n'
         'end')

VILLAGE = {'Master Renzo': ('NPC 22', RENZO), 'Kunoichi Mei': ('NPC 13', MEI),
           'Illusionist Ren': ('NPC 25', REN), 'Chief Haru': ('NPC 26', HARU)}


# Gemini's Veil-Gate Shrine keeper (2026-12-20, Pokemon-only Fernveil) hands over the Froakie (12) and the Greninjite
# (16): pf_fv_shrine (127) keeps those lines, gives the Froakie through the registry and adds the B-Rank Shedinja
# (Reuben 2026-12-21, the one complete-counter exception).
SHRINE = ('Shedinja (Veil-Gate Shrine)', 'Followers/SHEDINJA',
          S('pf_fv_shrine   # its gifts: pf_event_gift(:FV_FROAKIE), pf_event_gift(:FV_SHEDINJA)'))


def step_event(name, at, sprite, d, key, step):
    shown = page([{'comment': 'Condition: quest_step(:FV_SCROLL) == :%s' % step}, S('pf_trial_talk(:%s)' % key)], sprite, d)
    return ev(name, at, page([]), shown)


CHASE = {
    (160, '160_ebbmouth.yaml'): [step_event('Fernveil: Dockhand', (12, 50), 'NPC 20', 'up', 'FV_DOCKHAND', 'ebbmouth')],
    (712, '712_the_whalebone_road.yaml'): [step_event("Fernveil: Kage's decoy", (25, 71), 'NPC 21', 'up', 'FV_KAGE_ROAD', 'whalebone')],
    (300, '300_rimeholt_thanes_harbour.yaml'): [step_event('Fernveil: Kage', (29, 22), 'NPC 21', 'down', 'FV_KAGE_QUAY', 'quay')],
}


def main():
    n = 0
    for name, (sprite, cmd) in VILLAGE.items():
        got = SL.set_pages('530_fernveil.yaml', 530, name, [page([cmd], sprite, 'down')], tag=TAG)
        n += got
    name, sprite, cmd = SHRINE
    n += SL.set_pages('530_fernveil.yaml', 530, name, [page([cmd], sprite, 'down')], tag=TAG)
    for (mid, spec), events in CHASE.items():
        SL.patch(spec, mid, events, tag=TAG)
    print('story_zzz_fernveil: %d village events re-routed, chase events on %s' % (n, ', '.join(str(m) for m, _ in CHASE)))


def _same(spec_file, mid, name, pages):
    import yaml
    for chunk in open(os.path.join(SL.HERE, 'specs', spec_file), encoding='utf-8').read().split('\n---\n'):
        doc = yaml.safe_load(chunk)
        if doc and doc.get('id') == mid:
            return any(e.get('name') == name and e.get('pages') == [dict(p, story=TAG) for p in pages]
                       for e in doc.get('events') or [])
    return False


if __name__ == '__main__':
    main()
