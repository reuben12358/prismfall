#!/usr/bin/env python3
"""Chapter 13's road: eight trainers between Kingsmead and Antumbra (Claude, 2027-01-02; who they are and what they say: Gemini, REVIEW 96 PROPOSAL 5.2).

The chapter had two trainers on four roads, where every other has thirteen or more.  Yesterday's Road (772) stays empty on purpose: it's the quiet one.
Three stand on the Obsidian Barrows (760, Inverse), three in Spinefall Gorge (761, Desert), two on the Vertebrae (773, Mountain).  Reboot saves only (RB ...).
Three names are changed from the proposal: Nessa is Galar's own Gym Leader, and Kaia and Oswin are on other people already.

    python3 -I layouts/story_reboot_ch13_road.py && python3 -I build.py 760 761 773 --no-preview
"""
import glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL  # noqa: E402

TAG = 'story_reboot_ch13_road'
T = lambda cls, name, at, face, field, intro, after, sprite=None: dict(type='trainer', name='RB Road %s' % name, at=list(at), sprite=sprite or 'trainer_' + cls, dir=face, sight=3, trainer=[cls, name], intro=intro, after=after, field=field)
ROAD = {
    760: [T('CHANNELER', 'Marenne', (39, 29), 'up', 'INVERSE', 'Walk softly between the barrow stones. The embers here answer every footstep.', "Keep to the basalt ridge south if you're bound for Spinefall."),
          T('HIKER', 'Torben', (34, 50), 'right', 'INVERSE', "Barrow slate cuts boots to ribbons! Let's see if your team holds better leather.", "My pack-donkey won't go past Yesterday's Road. Smart beast."),
          T('HEXMANIAC', 'Hettie', (45, 38), 'up', 'INVERSE', "Did you hear the bell ring before you crossed the stile? It wasn't the cathedral.", "Antumbra keeps its echoes stacked neat, if you don't kick the cairns.")],
    761: [T('BLACKBELT', 'Halrik', (21, 58), 'right', 'DESERT', 'Wind cuts straight down Spinefall! Spar with me or freeze in your tracks!', 'Careful on the narrow bridge ahead; gusts push sideways.'),
          T('POKEMONRANGER_F', 'Maelle', (54, 36), 'left', 'DESERT', "Gorge patrol! Every trainer headed for Antumbra's crypts gets a readiness check.", 'Watch the scree slopes; wild packs hunt along the ledges.'),
          T('RUINMANIAC', 'Ewart', (53, 40), 'left', 'DESERT', 'These gorge pillars predate the Concord by five centuries! Care to test old stone?', 'Most folks hurry past without looking up at the relief carvings.')],
    773: [T('ENGINEER', 'Varek', (32, 84), 'right', 'MOUNTAIN', 'Spire Deep-Works maintenance shift! Clear the cable deck or battle for right of way!', 'Half these relay struts hum louder every week since the drills started.'),
          T('COOLTRAINER_M', 'Ronan', (27, 63), 'up', 'MOUNTAIN', 'Every ridge from Cragholm to the Barrows meets right here. Show me your climb.', "Heal up before Gravenmoor; Ysolde doesn't waste a single turn.")],
}

def main():
    for mid, evs in ROAD.items():
        f = glob.glob(os.path.join(SL.HERE, 'specs', '%d_*.yaml' % mid))[0]; SL.patch(f, mid, evs, tag=TAG); print(mid, len(evs))

if __name__ == '__main__': main()
