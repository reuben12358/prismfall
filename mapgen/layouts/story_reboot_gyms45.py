"""Story reboot, Gyms 13-18: the Warden in each arena and the two gym doors on old steps, for a reboot save
(Gemini, 2026-12-17; follows Claude's story_reboot_gyms.py, whose warden() builds each one).

design/REBOOT_ACTS45_PREFLIGHT.md: every Act IV-V Warden fights on an old step or ends by setting one (Bastian
on CH14_STEP 6, Nyx's after-page on CH17_STEP 4, Celestine/Sigrun on CH18/CH19 steps...), and two gym doors test old
values (Cragholm's on V135, Gravenmoor's on CH15_STEP). On a reboot save 053 takes the old ones out (RETIRED) and the
"RB ..." ones below stand on the same tiles:

  * the Warden's battle, badge and TM, unchanged (Prismfall.gym_battle / award_badge: 053's GYM_STEPS moves the
    chapter on - 13..18 were added there with this file);
  * then the lines of story/62-67_REBOOT_SCRIPT_CH13-18.md for after each gym. The Ch15 and Ch16 scripts give Magnus
    and Nyx no spoken line after the badge (Nyx's block is Brann's Mega Ring and the Act IV ledger, which
    story_reboot_ch16.py plays from Brann's autorun), so each gets one short line written here (EXTRA).
  * Cragholm's gym door opens at RB_CH13_STEP 1, Gravenmoor's at RB_CH14_STEP 1 (the scripts' "gym opens" steps).

    python3 -I layouts/story_reboot_gyms45.py && python3 -I build.py 360 373 380 394 413 433 454 474 805 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
import story_reboot_gyms as G
from story_reboot_ch1 import NAMES
from story_reboot_roads import old, door

TAG = 'reboot_gyms45'
NAMES.update({'BASTIAN': 'Bastian', 'YSOLDE': 'Ysolde', 'MAGNUS': 'Magnus', 'NYX': 'Nyx',
              'CELESTINE': 'Celestine', 'SIGRUN': 'Sigrun'})

GYMS = {
    13: ('373_cragholm_gym_warden_arena.yaml', 373, 'Warden Bastian Ore', 'RB Bastian', 1,
         '62_REBOOT_SCRIPT_CH13.md', '## Map 373'),
    14: ('394_gravenmoor_gym_warden_arena.yaml', 394, 'Warden Ysolde Ashgrave', 'RB Ysolde', 0,
         '63_REBOOT_SCRIPT_CH14.md', '## Map 394'),
    15: ('413_cogsworth_gym_413.yaml', 413, 'Warden Magnus', 'RB Magnus', 0, None, None),
    16: ('433_underveil_gym_433.yaml', 433, 'Warden Nyx', 'RB Nyx', 0, None, None),
    17: ('454_gloaming_gym_arena.yaml', 454, 'Warden Celestine Aubade', 'RB Celestine', 0,
         '66_REBOOT_SCRIPT_CH17.md', '## Map 454'),
    18: ('474_wyrmrest_gym_arena.yaml', 474, 'Warden Sigrun Ashfall', 'RB Sigrun', 0,
         '67_REBOOT_SCRIPT_CH18.md', '## Map 474'),
}

# (portrait, mood, line) - written here: the scripts have no spoken line for these two after the badge
EXTRA = {
    15: [('MAGNUS', 'serious', "Badge Fifteen. Steel that held under pressure."),
         ('MAGNUS', 'serious', "The Hanging Stair down to Underveil is open to you, \\PN.")],
    16: [('NYX', 'serious', "Badge Sixteen. Don't leave yet."),
         ('NYX', 'serious', "Brann came down from Cindervault this morning. He's been waiting for you.")],
}

_script_lines = G.script_lines


def script_lines(fname, heading):
    for n, g in GYMS.items():
        if g[5] is None and fname == ('EXTRA', n):
            return EXTRA[n]
    return _script_lines(fname, heading)


def wardens():
    G.script_lines = script_lines
    out = []
    for n in sorted(GYMS):
        spec, mid, old_name, name, idx, sfile, heading = GYMS[n]
        G.GYMS[n] = (spec, mid, old_name, name, idx, sfile or ('EXTRA', n), heading)
        res = G.warden(n)
        if n == 16:
            # Remove old-plot "Meridian" reference copied from old Warden Nyx's intro
            def _scrub(obj):
                if isinstance(obj, str):
                    return obj.replace("Meridian's house-call", "the Directorate's house-call")
                if isinstance(obj, list):
                    return [_scrub(x) for x in obj]
                if isinstance(obj, dict):
                    return {k: _scrub(v) for k, v in obj.items()}
                return obj
            res = (res[0], res[1], _scrub(res[2]))
        out.append(res)
        del G.GYMS[n]
    G.script_lines = _script_lines
    return out


def gym_doors():
    out = []
    e = old('360_cragholm.yaml', 360, lambda n: n == 'Cragholm Gym Door')[0]
    c = e['pages'][0]['commands'][0]
    out.append(('360_cragholm.yaml', 360, door(e, 'RB Cragholm Gym Door', c['else'], c['then'],
                                              {'var': ['RB_CH13_STEP', 1]})))
    e = old('380_gravenmoor.yaml', 380, lambda n: n == 'Hollow Cathedral Gym 14 Door (390)')[0]
    c = e['pages'][0]['commands'][0]
    shut = c['else'] + ["The Cathedral doors are barred. Warden Ysolde is at the Lantern Hospice."]
    out.append(('380_gravenmoor.yaml', 380, door(e, 'RB Gravenmoor Gym Door', shut, c['then'],
                                              {'var': ['RB_CH14_STEP', 1]})))
    return out


def barrow_doors():
    """805: the Barrow-Door Into the Sky opens on old CH15_STEP 9; the reboot's Giratina trial (806, story_reboot_ch14.py)
    waits beyond it from RB_CH14_STEP 2 (Ysolde's badge). Shut, it is the old door's slide and step back."""
    out = []
    for e in old('805_barrow_sanctum.yaml', 805, lambda n: n.startswith('Barrow-Door Into the Sky')):
        c = e['pages'][0]['commands'][0]
        go = next(x for x in c['then'] if isinstance(x, dict) and 'pbConfirmMessage' in str(x.get('if', '')))
        out.append(door(e, 'RB ' + e['name'], c['else'], [go], {'var': ['RB_CH14_STEP', 2]}))
    return out


def main():
    for spec, mid, e in wardens():
        SL.patch(spec, mid, [e], tag=TAG)
    for spec, mid, e in gym_doors():
        SL.patch(spec, mid, [e], tag=TAG)
    SL.patch('805_barrow_sanctum.yaml', 805, barrow_doors(), tag=TAG)
    print('story_reboot_gyms45: 373, 394, 413, 433, 454, 474 (the Wardens), 360, 380 (the gym doors), 805 (the Barrow door) patched')


if __name__ == '__main__':
    main()
