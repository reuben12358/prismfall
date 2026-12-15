"""RETIRED 2026-12-14: the coast road no longer asks for a seal.

This layer (2026-12-09) kept a player from walking the Ferrymen's Mile (520) to Saltmere without Kaito's seal, while
Kaito's Accord Proving Ring in Ferrow's Landing was Gym 1. Reuben (2026-12-14): "move kaito back to wherever he was
and put dorian as the first gym leader with the cap being 25". Kaito is Gym 8 again, at the Ironreach gym (270-274);
Dorian, in Saltmere, is Gym 1, so the first seal is won past this road and nothing here can ask for it.

It now only takes its own pages back off the five events (tagged gym1_gate): the barriers open from Chapter 2 and the
guard says his own lines, as before 2026-12-09. Re-runnable; a second run changes nothing.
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


def main():
    n = SL.patch(SPEC, MID, [], {name: [] for name in BARRIERS + [GUARD]}, TAG)
    print('map %d: the coast road is open from Chapter 2 again (%d events on the map; %s pages removed)' % (MID, n, TAG))


if __name__ == '__main__':
    main()
