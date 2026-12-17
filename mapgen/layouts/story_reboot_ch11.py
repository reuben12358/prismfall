"""Story reboot, Chapter 11 "Stormwatch Spire": story/60_REBOOT_SCRIPT_CH11.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V160 RB_CH11_STEP, Cap 67, Odessa Gym 11):
  0 Anchorhold (730) -> Airship Windcutter Deck (733): Dr. Solis mid-air boarding battle
    (DOCTOR_SOLIS 1, Mountain) -> lands on Skyreach Mast Ward (320)                                 -> 1
  1 Skyreach Mast Ward (320): Odessa's evacuation outside Gym -> cuts to Playable POV #3 MILA
    (Loadout 8) on Stormwatch Spire 744 -> 745 -> 746 Roof vs FIXER_VEX 4 -> returns to 320         -> 2 (Gym 11 opens)
  2 Skyreach Gym 11 (333, Odessa): badge hook in 053_StoryReboot.rb                                 -> 3 (V102 = 12)

Side content:
  - Travelling Octave #5 (Jolteon Specialist, Map 324 Skybridge Ward) -> banks :THUNDERSTONE.

    python3 -I layouts/story_reboot_ch11.py && python3 -I build.py 730 733 320 324 744 746 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch11'
STEP = 'RB_CH11_STEP'
NAMES.update({'SOLIS': 'Dr. Solis', 'MILA': 'Mila', 'ODESSA': 'Odessa', 'VEX': 'Vex'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH11_STEP >= n
CH11 = {'var': ['STORY_CHAPTER', 11]}
INTER8 = {'var': ['INTERLUDE_ACTIVE', 8]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]


# ---- 730: Anchorhold — Airship Windcutter Boarding -----------------------------------------------------------------
def anchorhold():
    board = [
        N('Windcutter Captain', "Skyreach flight's cast off and engines are hot! Ready to board the Windcutter, \\PN?"),
        CH(['Board the Windcutter for Skyreach.', 'Give me a minute.'],
           [[SE('Door enter')] + BLACK + [{'transfer': {'map': 733, 'x': 11, 'y': 11, 'dir': 'right'}}], []], cancel=1),
    ]
    return [
        ev('RB Windcutter Boarding', (27, 13),
           page([]),
           page(board, 'NPC 10', 'down', cond=CH11),
           page([N('Windcutter Captain', "Skyreach ferries are running on Odessa's courier schedule.")], 'NPC 10', 'down', cond=AT(1))),
    ]


# ---- 733: Airship Windcutter Deck — Dr. Solis Boarding Battle (Scene 11.1) -----------------------------------------
def windcutter():
    scene = [IF('$game_variables[160] == 0', FADEIN + [
        P('SOLIS', 'neutral', "Good afternoon, \\PN. Director Orin would prefer Tessa's Ossuary rubbings didn't reach Skyreach's broadcast tower."),
        P('SOLIS', 'serious', "Hand over the folio peacefully, and we'll escort your ship safely into Zenith airspace."),
        P('MILA', 'angry', "Not a chance! You just cracked half of Isenmar's coast—you're not shutting us up in mid-air!"),
        IF('setBattleRule("field", :MOUNTAIN); TrainerBattle.start(:DOCTOR_SOLIS, "Dr. Solis", 1)', [
            P('SOLIS', 'shocked', "...Remarkable tactical adaptation at altitude. My thrusters are icing over—retreating!"),
            MV('RB Solis (Deck)', ['right', 'right', 'up', {'opacity': 0}]),
            SETV(1),
        ] + BLACK + [{'transfer': {'map': 320, 'x': 20, 'y': 32, 'dir': 'up'}}] + FADEIN),
    ])]
    return [
        ev('RB Solis Boarding', (1, 1), page([]), page(scene, cond=CH11, trigger='autorun'), page(HIDE, cond=AT(1))),
        ev('RB Solis (Deck)', (21, 11), page([]), page([], 'SOLIS', 'left', cond=CH11), page(HIDE, cond=AT(1))),
        ev('RB Mila (Deck)', (12, 12), page([]), page([], 'MILA', 'right', cond=CH11), page(HIDE, cond=AT(1))),
    ]


# ---- 320: Skyreach Mast Ward — Odessa Evacuation & Cut to Mila POV (Scene 11.2) ------------------------------------
def skyreach_mast():
    evac = [IF('$game_variables[160] == 1 && !pf_interlude?', [
        P('ODESSA', 'serious', "Mandate warrants are coming up the Tetherline—I'm scrambling evacuation skiffs for civilians right now."),
        P('MILA', 'serious', "Warden Odessa, give me access to Stormwatch Spire! I'll broadcast Tessa's Ossuary proof across all seven kingdoms while \\PN challenges you!"),
        P('ODESSA', 'happy', "Bold kid. Take my roof switchboard key—and watch out, Vex's crew was spotted near the Skybridge lift!"),
    ] + BLACK + [
        S('pfm_card(:PF_RB_MILA_CARD, "SIDE STORY — STORMWATCH SPIRE", "MILA")'),
        S('pf_interlude_start(8)'),
        {'transfer': {'map': 744, 'x': 10, 'y': 22, 'dir': 'up'}},
    ])]
    return [
        ev('RB Odessa (Evac)', (20, 12), page([]), page(evac, 'ODESSA', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Mila (Evac)', (19, 12), page([]), page(evac, 'MILA', 'right', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Gym door slate', (20, 13),
           page(evac, cond=AT(1), trigger='touch', through=True),
           page([], cond=AT(2), through=True)),
    ]


# ---- 744: Stormwatch Spire 1F — Mila POV Intro ---------------------------------------------------------------------
def spire_1f():
    intro = FADEIN + [
        P('MILA', 'serious', "Alright—Stormwatch Spire's roof switchboard is two flights up. Stay sharp, Frosmoth!"),
        {'selfswitch': ['A', True]},
    ]
    return [
        ev('RB Mila POV Start', (10, 22),
           page([]),
           page(intro, cond=INTER8, trigger='autorun'),
           page(HIDE, cond={'self': 'A'})),
    ]


# ---- 746: Stormwatch Spire Roof — Mila vs Vex at Switchboard (Scene 11.3) ------------------------------------------
def spire_roof():
    scene = [IF('pf_interlude?(8) && $game_variables[160] == 1', [
        P('VEX', 'smug', "Well well—the frost-kid from the ridge! Thought I'd snag Skyreach's Sky Plate while Odessa's busy!"),
        P('MILA', 'angry', "Get your hands off that relay, Vex! Every kingdom in Velmora is about to hear what Orin's really doing!"),
        IF('setBattleRule("field", :STORMFRONT); setBattleRule("canLose"); TrainerBattle.start(:FIXER_VEX, "Vex", 4)', [], []),
        SE('Anim/Blizzard'), {'wait': 16},
        SE('Phone'),
        N('Broadcast Relay', "Tessa's Ossuary survey proofs surge live across every Velmora receiver!"),
        P('VEX', 'angry', "Crazy frost-brat! You just fried my siphon! Wait till Orin spins this—you're ALL wanted fugitives!"),
        MV('RB Vex (Spire)', ['up', 'up', {'opacity': 0}]),
    ] + BLACK + [
        S('pf_interlude_end'),
        SETV(2),
        {'transfer': {'map': 320, 'x': 20, 'y': 14, 'dir': 'up'}},
    ] + FADEIN + [
        P('ODESSA', 'serious', "Mila's broadcast went through—and Orin already branded our whole crew fugitives. Step inside Skyreach Gym for Badge Eleven!"),
    ])]
    t = strips('RB Switchboard clash', [(x, 22) for x in (16, 17, 18)], INTER8, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev('RB Vex (Spire)', (17, 20), page([]), page(scene, 'VEX', 'down', cond=INTER8), page(HIDE, cond=AT(2))),
    ] + t


# ---- 324: Skybridge Ward — Travelling Octave #5 (Jolteon Specialist) -----------------------------------------------
def skybridge():
    talk = [IF('pfm?(:rb_octave5_done)',
               [N('Octave Singer (Gale)', "Your Thunder Stone is banked with our sixth voice. Fly fast!")],
               [N('Octave Singer (Gale)', "Up here the static sings. Can your squad outpace my Jolteon?"),
                CH(['Accept the Gale test.', 'Not yet.'],
                   [[IF('Prismfall::Reboot.wild_pair([[:JOLTEON, 66, 0]], :STORMFRONT)',
                        [N('Octave Singer (Gale)', "Lightning tempo! I've banked a Thunder Stone for the Octave's gift Eevee."),
                         S('Prismfall::Reboot.octave_bank(5, :THUNDERSTONE)'),
                         S('pfm_set(:rb_octave5_done)')],
                        [N('Octave Singer (Gale)', "Too fast in the crosswind—regroup and try again.")])],
                    []], cancel=1)])]
    return [ev('RB Octave #5 (Gale)', (26, 13), page(talk, 'trainer_OCTAVE_SINGER', 'down'))]


def main():
    SL.patch('730_anchorhold.yaml', 730, anchorhold(), tag=TAG)
    SL.patch('733_airship_windcutter_deck.yaml', 733, windcutter(), tag=TAG)
    SL.patch('320_skyreach_mast_ward.yaml', 320, skyreach_mast(), tag=TAG)
    SL.patch('324_skyreach_skybridge_ward.yaml', 324, skybridge(), tag=TAG)
    SL.patch('744_stormwatch_spire_1f.yaml', 744, spire_1f(), tag=TAG)
    SL.patch('746_stormwatch_spire_roof.yaml', 746, spire_roof(), tag=TAG)
    print('story_reboot_ch11: 730, 733, 320, 324, 744, 746 patched cleanly')


if __name__ == '__main__':
    main()
