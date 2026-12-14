"""The Mega Ring at the end of Act IV (Reuben, 2026-12-14): the stones and crystals that wait for it.

The Ring now comes at 15 badges (plugins/Prismfall Mega/001_Mega_Config.rb: Brann forges it, AS_FORGE_REMEMBERS). Every
stone or crystal becomes usable at max(its badges, 15), so rule R4 (it must not power up an answer to the next Warden)
and the S-band floor (an S-rated Mega waits for Act V, 16 badges; design/POKEMON_STRENGTH.md) move these pickups later:

  Blastoisinite, Altarianite, Alakazite, Gardevoirite, Sablenite      16 (Act V, after Nyx)
  Beedrillite, Scizorite, Metagrossite, Gengarite                     17 (after Celestine: Steel and Poison answer Fairy)
  Buginium Z, Fairium Z, Mimikium Z                                   16 (Bug and Fairy answer Nyx's Dark)

Each is a map owner's event that already checks `$player.badge_count >= N` before handing the stone over; only that
number changes (and the number the event's own message gives), in the events that hand out that item. The quests and the boss (Pinsirite, Salamencite, Mawilite) are
gated by their quests' unlocks (plugins/Prismfall Trials/114_Quests_Megas.rb). Runs after every other story layer, and a
second run changes nothing.
"""
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
import story_zzz_break_fixes as BF

# (spec file, map id, item, old badges, new badges)
GATES = [
    ('681_prism_falls.yaml', 681, 'BLASTOISINITE', 8, 16),
    ('703_gossamer_heartwood.yaml', 703, 'BEEDRILLITE', 9, 17),
    ('732_the_tetherline.yaml', 732, 'ALTARIANITE', 10, 16),
    ('345_lucent_athenaeum_sealed_stacks.yaml', 345, 'ALAKAZITE', 12, 16),
    ('752_the_looking_glass_wood.yaml', 752, 'GARDEVOIRITE', 13, 16),
    ('383_vane_hall.yaml', 383, 'SCIZORITE', 13, 17),
    ('804_barrow_of_the_wardens.yaml', 804, 'SABLENITE', 14, 16),
    ('403_strade_works_foundry.yaml', 403, 'METAGROSSITE', 14, 17),
    ('805_barrow_sanctum.yaml', 805, 'GENGARITE', 14, 17),
    ('780_the_jawbone_ridge.yaml', 780, 'BUGINIUMZ', 13, 16),
    ('785_darkglass_mine_b1f.yaml', 785, 'FAIRIUMZ', 13, 16),
    ('384_lantern_hospice.yaml', 384, 'MIMIKIUMZ', 13, 16),
]


def gate_map(spec_file, mid, item, old, new):
    path = os.path.join(SL.HERE, 'specs', spec_file)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    pat_old = re.compile(r'badge_count >= %d\b' % old)
    said_old = re.compile(r'\b%d( Warden)? (Seals|Badges|badges)\b' % old)        # "(Requires 8 Warden Seals.)" and the like
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        evs = doc.get('events') or []
        changed, seen = set(), 0
        for ei, ev in enumerate(evs):
            cmds = list(BF.scripts_in(ev.get('pages') or []))
            if not any(':' + item in c['script'] for c in cmds): continue
            for c in cmds:
                if ':' + item not in c['script'] and 'badge_count' not in c['script']: continue
                if 'badge_count >= %d' % new in c['script']: seen += 1
                if pat_old.search(c['script']) or (said_old.search(c['script']) and 'badge_count >= %d' % new in c['script']):
                    c['script'] = pat_old.sub('badge_count >= %d' % new, c['script'])
                    c['script'] = said_old.sub(lambda m: '%d%s %s' % (new, m.group(1) or '', m.group(2)), c['script'])
                    changed.add(ei)
        if changed:
            chunks[i] = BF.rewrite_events(chunk, evs, changed)
            open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        elif not seen:
            print('story_zzz_ring_gates: map %d: no %s event with a badge check of %d or %d - check it by hand' % (mid, item, old, new))
        return len(changed)
    raise SystemExit('story_zzz_ring_gates: no map %d in %s' % (mid, path))


def main():
    n = sum(gate_map(*g) for g in GATES)
    print('story_zzz_ring_gates: %d event(s) changed' % n)


if __name__ == '__main__':
    main()
