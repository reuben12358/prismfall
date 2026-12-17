"""Story reboot, Chapter 5 "Old Ink Under Sand": story/54_REBOOT_SCRIPT_CH5.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V154 RB_CH5_STEP, Cap 44, Sahar Gym 5):
  0 Sunbleach Flats (613): Roman's Wall (RIVAL_ROMAN 1, intentional wall, canLose=true)             -> 1
  1 Elector's Palace Mural Gallery (207): Dr. Solis & Tessa at Mural III (six-month survey seal)   -> 2
  2 Duneholt Gym 5 (213, Sahar): badge hook in 053_StoryReboot.rb                                   -> 3
  3 Ossuary of Dunes Script Vault (625): Unown frieze & Solis's Jewel of Life confession           -> 4 (V102 = 6)

Side content:
  - Travelling Octave #2 (Espeon Specialist, Map 606 Temple of the Noon Sun) -> banks :SUNSTONE.

    python3 -I layouts/story_reboot_ch5.py && python3 -I build.py 613 200 207 625 606 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch5'
STEP = 'RB_CH5_STEP'
NAMES.update({'ROMAN': 'Roman', 'TESSA': 'Tessa', 'SOLIS': 'Dr. Solis', 'SAHAR': 'Sahar'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH5_STEP >= n
CH5 = {'var': ['STORY_CHAPTER', 5]}


# ---- 613: Sunbleach Flats — Roman's Wall (Scene 5.1) ---------------------------------------------------------------
def sunbleach():
    win = [
        P('ROMAN', 'serious', "...Hmph. You actually read the switch-ins instead of panicking."),
        N('Roman', "Good. At least one person from Ferrow's boat belongs on this circuit."),
        N('Roman', "Duneholt's ahead. Tell Sahar the canyons are humming—her caravans are already rattled."),
    ]
    lose = [
        P('ROMAN', 'smug', "Told you. Lumen wasn't a fluke—you're still half a step slow for the inner circuit."),
        N('Roman', "Heal up in Duneholt, sharpen your team, and earn Badge Five. Next time I won't stop early."),
        SE('Heal'), {'heal': True},
    ]
    scene = [IF('$game_variables[154] == 0', [
        S('pfm_face("RB Roman", :player) rescue nil'),
        P('ROMAN', 'smug', "Took you long enough. Your red-scarf friend beat you here by twelve hours."),
        P('ROMAN', 'deadpan', "Walked into my six-on-six swinging like Lumen never happened. Didn't take down two of mine."),
        N('Roman', "He didn't even heal before bolting south toward the canyon road."),
        P('ROMAN', 'smug', "Let's see if you're made of sturdier brick than he is, \\PN. Full six. No excuses."),
        IF('setBattleRule("field", :DESERT); setBattleRule("canLose"); TrainerBattle.start(:RIVAL_ROMAN, "Roman", 1)',
           win, lose),
        MV('RB Roman', ['right', 'right', 'right', 'right', {'opacity': 0}]),
        SETV(1),
    ])]
    t = strips('RB Roman wall', [(x, 5) for x in range(51, 56)], CH5, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev('RB Roman', (53, 3), page([], 'ROMAN', 'down'), page(scene, 'ROMAN', 'down', cond=CH5), page(HIDE, cond=AT(1))),
        ev('RB Roman Weavile', (54, 3), page([], 'Followers/WEAVILE', 'down'),
           page([SE('Cries/WEAVILE')], 'Followers/WEAVILE', 'down', cond=CH5), page(HIDE, cond=AT(1))),
    ] + t


# ---- 207: Elector's Palace Mural Gallery — Dr. Solis & Tessa at Mural III (Scene 5.2) ------------------------------
def mural_gallery():
    scene = [IF('$game_variables[154] == 1', [
        P('TESSA', 'shocked', "Hold on—those brass calipers! You're with Director Orin's Directorate!"),
        P('SOLIS', 'neutral', "Dr. Solis. Ecological Directorate—Field Archivist. And you must be the two from Lumen."),
        P('SOLIS', 'happy', "Breathe, child. I'm copying sandstone, not stealing it. Look at the third panel."),
        N('Dr. Solis', "Eighteen facets—seventeen elemental Plates and one blank keystone. The Jewel of Life."),
        P('TESSA', 'angry', "You stole Lumen's Zap Plate last week!"),
        P('SOLIS', 'neutral', "Stabilized an unstable municipal drain, Miss Tessa. There is a difference."),
        N('Dr. Solis', "When Warden Sahar finishes testing you in the arena, tell her the dunes are already shifting."),
        MV('RB Dr. Solis', ['right', 'right', 'right', 'right', {'opacity': 0}]),
        P('TESSA', 'serious', "\\PN—look at the wax stamp she dropped by the plinth."),
        N('Tessa', '"DIRECTORATE FIELD SURVEY — OSSUARY OF DUNES." Dated SIX MONTHS BEFORE LUMEN\'S BLACKOUT.'),
        P('TESSA', 'angry', "Orin didn't improvise a single thing! Beat Sahar first—then we're going into that Ossuary!"),
        SETV(2),
    ])]
    t = strips('RB Mural III trigger', [(x, 6) for x in (24, 25, 26)], AT(1), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev('RB Dr. Solis', (25, 5), page([]), page(scene, 'SOLIS', 'up', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Tessa (Mural)', (23, 6), page([]), page(scene, 'TESSA', 'right', cond=AT(1)), page(HIDE, cond=AT(2))),
    ] + t


# ---- 200: Duneholt — Soft gate note before Mural III ---------------------------------------------------------------
def duneholt():
    note = [
        N("Sahar's Aide", "Warden Sahar's reviewing Mural Gallery reports inside the Elector's Palace right now."),
        N("Sahar's Aide", "Check in with your friend Tessa at the Mural Gallery first—the Dig opens right after."),
        BACK,
    ]
    return [
        ev('RB Gym 5 gate', (8, 39),
           page(note, cond=CH5, trigger='touch', through=True),
           page([], cond=AT(2), through=True)),
    ]


# ---- 625: Ossuary of Dunes Script Vault — Unown Frieze & Solis's Proof (Scene 5.3) ---------------------------------
def script_vault():
    scene = [IF('$game_variables[154] == 3', [
        P('TESSA', 'angry', "Got you! Six-month-old Directorate survey seals—you've been mapping every buried Plate in Velmora!"),
        P('SOLIS', 'neutral', "Correct. Because Velmora's seventeen buried Plates are fracturing faster than any Warden admits."),
        N('Dr. Solis', "Leave them scattered, and the sea-caves, dunes, and glaciers fail one by one within a decade."),
        P('SOLIS', 'serious', "Rebind the Jewel at Crownhaven's Crucible, and Velmora endures. Even if the Wardens hate us."),
        P('TESSA', 'shocked', "You can't rip the climate anchors out of seven kingdoms and call it rescue!"),
        P('SOLIS', 'neutral', "Watch the Leach Road south toward Mirefen, children. The blackout runoff is already there."),
        SE('Anim/Teleport'),
        MV('RB Dr. Solis (Vault)', [{'opacity': 0}]),
        P('TESSA', 'serious', "She left her survey folio behind—wait, no, she WANTED us to read the coordinates."),
        N('Tessa', "\\PN, Juno's sampling soil on Wormwood Lea south of here. Let's bring this straight to Mirefen!"),
        SETV(4),
        {'var': ['STORY_CHAPTER', 6]},
    ])]
    t = strips('RB Script Vault trigger', [(x, 12) for x in range(15, 19)], AT(3), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(4), through=True))
    return [
        ev('RB Dr. Solis (Vault)', (16, 10), page([]), page(scene, 'SOLIS', 'down', cond=AT(3)), page(HIDE, cond=AT(4))),
        ev('RB Tessa (Vault)', (15, 13), page([]), page(scene, 'TESSA', 'up', cond=AT(3)), page(HIDE, cond=AT(4))),
    ] + t


# ---- 606: Temple of the Noon Sun — Travelling Octave #2 (Espeon Specialist) ----------------------------------------
def noon_temple():
    talk = [IF('pfm?(:rb_octave2_done)',
               [N('Octave Singer (Noon)', "Your Sun Stone is banked with our sixth voice. Seek the rest of the Octave!")],
               [N('Octave Singer (Noon)', "Noon sun sharpens every mind. Test your lead against my Espeon's rhythm?"),
                CH(['Accept the Noon test.', 'Another time.'],
                   [[IF('Prismfall::Reboot.wild_pair([[:ESPEON, 43, 0]], :MINDSCAPE)',
                        [N('Octave Singer (Noon)', "Clean focus! I've banked a Sun Stone for the Octave's gift Eevee."),
                         S('Prismfall::Reboot.octave_bank(2, :SUNSTONE)'),
                         S('pfm_set(:rb_octave2_done)')],
                        [N('Octave Singer (Noon)', "The glare threw you off—regroup and come back whenever you're ready.")])],
                    []], cancel=1)])]
    return [ev('RB Octave #2 (Noon)', (8, 10), page(talk, 'trainer_OCTAVE_SINGER', 'down'))]


def main():
    SL.patch('613_sunbleach_flats.yaml', 613, sunbleach(), tag=TAG)
    SL.patch('207_electors_palace_mural_gallery.yaml', 207, mural_gallery(), tag=TAG)
    SL.patch('200_duneholt_terrace_bazaar.yaml', 200, duneholt(), tag=TAG)
    SL.patch('625_ossuary_of_dunes_script_vault.yaml', 625, script_vault(), tag=TAG)
    SL.patch('606_temple_of_the_noon_sun.yaml', 606, noon_temple(), tag=TAG)
    print('story_reboot_ch5: 613, 207, 200, 625, 606 patched cleanly')


if __name__ == '__main__':
    main()
