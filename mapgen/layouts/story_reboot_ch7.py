"""Story reboot, Chapter 7 "Embers on the Ashmarch": story/56_REBOOT_SCRIPT_CH7.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V156 RB_CH7_STEP, Cap 52, Brann Gym 7):
  0 Cindervault Forge Terraces (240): Brann vs Daro at Foundry Gate (RADICAL_DARO 1, Superheated)   -> 1 (Gym 7 opens)
  1 Cindervault Gym 7 (253, Brann): 053 sets :rb_ch7_gym_won -> exiting to 240 cuts to Playable POV #2 REID (Loadout 7)
  1 The Ashmarch (660): Playable POV #2 REID (Stoutland/Luxray/Floatzel/Mudsdale/Lycanroc Lv 49) vs RADICAL_DARO 2
    & Ilana's hand (Choice GO :GO_RB_ASHMARCH_SIGN or refuse -> pf_interlude_end, return to 240)   -> 2 (V102 = 8)

Side content:
  - Travelling Octave #3 (Flareon Specialist, Map 641 Lake Sallow) -> banks :FIRESTONE.

    python3 -I layouts/story_reboot_ch7.py && python3 -I build.py 240 660 641 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHAKE, FLASH, SHOW, GONE, BUBBLE, TURN, WALK, extra      # the stage business

TAG = 'reboot_ch7'
STEP = 'RB_CH7_STEP'
NAMES.update({'DARO': 'Daro', 'BRANN': 'Brann', 'REID': 'Reid', 'ILANA': 'Ilana', 'MILA': 'Mila'})


# For whoever draws this map: who stands where, what they walk over, and the squares that start the scene. Nobody may be able to get from `start` to
# `goal` without stepping on one of those. story_zzz_sightings.py --squares reads this table.
STAIR = {'map': 240, 'mila': (27, 27), 'mila by the cart': (26, 36), 'you': (27, 32), 'trigger': [(x, 32) for x in (25, 26, 27, 28, 29)],      # the foot of the stair up to the square
         'walked': [(27, y) for y in range(27, 33)] + [(28, y) for y in range(31, 37)] + [(27, 36)], 'start': [(28, 35)], 'goal': (21, 4)}


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH7_STEP >= n
CH7 = {'var': ['STORY_CHAPTER', 7]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]


# ---- 240: Cindervault — Foundry Gate vs Daro (7.1) & Post-Gym Cut to Reid POV (7.2) --------------------------------
# Daro has a hand on the intake lever and two of his at his back; Brann is between them and it.
BRANN_F, DARO_F, LEVER_F = 'RB Brann (Forge)', 'RB Daro (Forge)', 'RB Intake lever (Forge)'
HIS = ['RB Radical %d (Forge)' % i for i in (1, 2)]
MIL_S = 'RB Mila (Forge stair)'
HOT, COOL = {'tone': [38, -12, -40, 10, 10]}, {'tone': [0, 0, 0, 0, 16]}


def cindervault():
    gate_scene = [IF('$game_variables[156] == 0', [
        MV('player', ['turn_up']), SE('Anim/Fire1'), SHAKE(1, 6, 14), {'wait': 6},
        P('DARO', 'angry', "Lumen went dark, Brann! Crownhaven bled our vents dry all winter while Ashkaar families burned floorboards!"),
        N('Daro', "Crack the Caldera intake NOW—let the Flame Plate shatter before Orin's clean-coat thieves march down here!"),
        SE('Switch'), TURN(LEVER_F, 'right'), SE('Anim/Fire2'), HOT, SHAKE(4, 8, 22), *[MV(n, [{'jump': [0, 0]}], wait=False) for n in HIS], {'wait': 10},
        MV(BRANN_F, ['turn_right', {'jump': [0, 0]}]), SE('Anim/metal'), TURN(LEVER_F, 'left'), COOL, {'wait': 8},                        # he hauls it back
        P('BRANN', 'angry', "Listen to yourself, Daro! Pull that pin and molten slag floods the Slag Ward in ninety seconds!"),
        N('Brann', "Three hundred miners are eating supper down there—YOUR neighbors, YOUR cousins! You call burying them freedom?!"),
        P('DARO', 'angry', "Better buried on our own iron than chained to Zenith's valves!"),
        TURN(DARO_F, 'face_player', wait=False), *[TURN(n, 'face_player', wait=False) for n in HIS], {'waitmove': True},
        N('Daro', "And YOU—badge-clipper from Lumen! Keep walking or step onto the grates!"),
        *WALK(28, 35, 'up', first='x'), MV(BRANN_F, ['turn_down']), MV('player', ['up', 'turn_right']),
        P('BRANN', 'serious', "Stand beside me, \\PN! Nobody cracks Cindervault's hearth on my shift!"),
        IF('setBattleRule("field", :VOLCANIC); TrainerBattle.start(:RADICAL_DARO, "Daro", 1)', [
            P('DARO', 'angry', "Tch... fine! Keep your precious foundry tonight, Brann! See how long Crownhaven lets you hold it!"),
            N('Daro', "We're taking the Ashmarch west—we'll see how brave your little circuit stars are out in the ash!"),
            *[MV(n, ['through_on', 'wait %d' % (4 * i), {'speed': 4}, 'down 3', 'left 5', {'opacity': 0}], wait=False) for i, n in enumerate(HIS)],
            MV(DARO_F, ['through_on', {'speed': 4}, 'down 3', 'left 6', {'opacity': 0}]), {'wait': 8},
            MV(BRANN_F, ['turn_right', 'wait 6']), SE('Mining hammer'), MV(LEVER_F, [{'jump': [0, 0]}]), {'wait': 6}, MV(BRANN_F, ['face_player']),   # he knocks the pin in with his fist
            P('BRANN', 'serious', "Good iron in your stance, kid. You didn't flinch when the heat climbed."),
            N('Brann', "Daro's half-right about Crownhaven's winters—and dead wrong about burning his own kin to prove it."),
            N('Brann', "A smith doesn't crack his own anvil just because he hates the landlord."),
            P('BRANN', 'happy', "The Flame Plate stays bolted in my hearth. Step into Cindervault Gym when you're ready for Badge Seven!"),
            SETV(1),
        ]),
    ])]

    # Autorun when player steps out of Cindervault Gym 7 after earning Badge 7 (:rb_ch7_gym_won set by 053)
    cut_to_reid = [IF('pfm?(:rb_ch7_gym_won) && $game_variables[156] == 1 && !pf_interlude?', [
        P('BRANN', 'serious', "Hold it, \\PN—a miner just ran in off the Ashmarch gasping for air!"),
        N('Brann', "Says a kid in an orange jacket marched straight into Daro's ambush alone, shouting he didn't need backup!"),
    ] + BLACK + [
        S('pfm_card(:PF_RB_REID_CARD, "SIDE STORY — THE ASHMARCH", "REID")'),
        S('pf_interlude_start(7)'),
        {'transfer': {'map': 660, 'x': 95, 'y': 35, 'dir': 'left'}},
    ])]

    # On the stair up to the square, with Daro just gone: Mila is on her way down it to an oil cart, and she has seen Reid. (PF-79, SCRIPTBOOK 4.2; the
    # words are Gemini's.) Then she's by the cart until you've been to the gym. STAIR has the squares.
    hurry = P('MILA', 'serious', "Take Brann's match quick, then watch Reid's back. He walks too fast when he's hurt.")
    oil = [IF('$game_variables[156] == 1 && !pfm?(:rb_ch7_mila_run)', [
        S('pfm_set(:rb_ch7_mila_run)'),
        MV(MIL_S, [{'opacity': 255}, {'speed': 4}, 'down 4', {'speed': 3}], wait=False), *WALK(*STAIR['you'], 'up', first='x'), {'waitmove': True},
        MV(MIL_S, [{'jump': [0, 0]}]),
        P('MILA', 'happy', "\\PN! Good timing. Gran sent me down for winter lamp-oil before the passes freeze."),
        TURN(MIL_S, 'up'), {'wait': 10}, TURN(MIL_S, 'down'),
        P('MILA', 'sad', "Funny thing: I passed Reid stomping out the west gate toward the Ashmarch alone."),
        P('MILA', 'serious', "Looked furious after Lumen. Told me he didn't need backup and wouldn't take hot tea."),
        SE('Anim/Fire1'), TURN(MIL_S, 'right'), {'wait': 10}, TURN(MIL_S, 'down'),
        P('MILA', 'angry', "Ashkaar's forge-smoke smells ugly tonight, \\PN. Daro's crew isn't done out there."),
        P('MILA', 'neutral', "I have to get this oil cart on the road before dark, or Frostwick's stoves run dry."),
        hurry,
        MV(MIL_S, ['through_on', {'speed': 4}, 'right', 'down 5', 'left 2', 'turn_left']),
        S('$game_map.need_refresh = true'),                                     # and the Mila who stands by the cart is on the same square
    ])]
    stair = strips('RB Forge stair', STAIR['trigger'], AT(1), oil)
    for e in stair: e['pages'].append(page([], cond=AT(2), through=True))
    mila = [
        extra(MIL_S[3:], STAIR['mila'], 'MILA', 'down', AT(1), AT(2), cond='!map_flag(:rb_ch7_mila_run)'),
        extra('Mila (oil cart)', STAIR['mila by the cart'], 'MILA', 'left', AT(1), AT(2), cond='map_flag(:rb_ch7_mila_run)', hidden=False, through=False, cmds=[MV('self', ['face_player']), hurry, MV('self', ['turn_left'])]),
    ]

    gym_shut = [
        N('Foundry Guard', "Warden Brann's holding the south terrace against Ashkaar radicals right now!"),
        N('Foundry Guard', "Heat's already flaring down by the vent-locks—head south before Daro blows a valve!"),
        BACK,
    ]
    t = strips('RB Forge standoff', [(28, 36), (29, 36)], CH7, gate_scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev('RB Brann (Forge)', (28, 33), page([], 'BRANN', 'down'), page(gate_scene, 'BRANN', 'down', cond=CH7), page(HIDE, cond=AT(1))),
        ev('RB Daro (Forge)', (29, 34), page([]), page(gate_scene, 'DARO', 'up', cond=CH7), page(HIDE, cond=AT(1))),
        extra(LEVER_F[3:], (29, 33), 'pf_box_lever', 'left', CH7, AT(1), hidden=False),
        extra(HIS[0][3:], (27, 34), 'trainer_ASHKAAR_SOLDIER_M', 'right', CH7, AT(1), hidden=False),
        extra(HIS[1][3:], (27, 35), 'trainer_ASHKAAR_SOLDIER_F', 'up', CH7, AT(1), hidden=False),
        ev('RB Gym 7 gate', (21, 3), page(gym_shut, cond=CH7, trigger='touch', through=True), page([], cond=AT(1), through=True)),
        ev('RB Cut to Reid POV', (1, 1),
           page([]),
           page([{'comment': 'Condition: map_flag(:rb_ch7_gym_won)'}] + cut_to_reid, cond=AT(1), trigger='autorun'),
           page(HIDE, cond=AT(2))),
    ] + t + stair + mila


# ---- 660: The Ashmarch — Playable POV #2 REID (Loadout 7, Scene 7.2) -----------------------------------------------
DARO_A, ILA_A, GARD, STOUT = 'RB Daro (Ashmarch)', 'RB Ilana (Ashmarch)', 'RB Gardevoir (Ashmarch)', "RB Reid's Stoutland (Ashmarch)"
CREW, RIDGE = ['RB Radical %d (Ashmarch)' % i for i in (1, 2)], ['RB Radical %d (Ashmarch)' % i for i in (3, 4, 5, 6)]


def ashmarch():
    reid_start = FADEIN + [
        P('REID', 'sad', "Six to zero in Lumen. Didn't even scratch Ilana's lead. And Mina saw every second of it."),
        P('REID', 'serious', "Then Roman took my whole team apart on Sunbleach Flats. I got one of his. One."),
        P('REID', 'angry', "Everybody keeps looking past me for \\PN! 'Sit tight, Reid—\\PN will handle it!'"),
        P('REID', 'serious', "Not tonight. I clear Daro's ambush off the Ashmarch myself, and nobody calls me dead weight again."),
        {'selfswitch': ['A', True]},
    ]
    refuse_branch = [
        MV('player', ['dir_fix_on', 'right', 'dir_fix_off']),
        P('REID', 'sad', "...No. I'm not trading my friends for a clean coat."),
        P('REID', 'serious', "Whatever's broken in Lumen, I'll fix it without selling out \\PN."),
        P('ILANA', 'neutral', "Admirable. And exhausting."),
        P('ILANA', 'happy', "Nobody asked you to betray anyone tonight, Reid. Just remember who actually showed up on this road."),
        N('Ilana', "When tin badges stop feeling like enough, you know which frequency to call."),
        MV(GARD, ['through_on', 'wait 6', 'turn_up', 'up 3', {'opacity': 0}], wait=False), MV(ILA_A, ['through_on', 'up 5', {'opacity': 0}]), {'wait': 14}, SE('Cries/STOUTLAND'), MV(STOUT, ['turn_right']), TURN('player', 'down'),
        P('REID', 'sad', "...Shut up. I don't need her. I don't need ANY of them..."),
    ] + BLACK + [
        S('pf_interlude_end'),
        SETV(2),
        {'var': ['STORY_CHAPTER', 8]},
        {'transfer': {'map': 240, 'x': 21, 'y': 5, 'dir': 'down'}},
    ] + FADEIN

    sign_branch = [
        P('REID', 'sad', "...Mina's block is still dark. And I'm sick of losing with nothing to show for it."),
        P('REID', 'serious', "If Orin can put Lumen's lights back on—fine. Give me the coat."),
        P('ILANA', 'happy', "A sensible choice, Reid. Come—we have a great deal to prepare before \\PN reaches Ironreach."),
        S('pf_interlude_end'),
        S('Prismfall.game_over(:GO_RB_ASHMARCH_SIGN)'),
    ]

    ambush = [IF('pf_interlude?(7) && $game_variables[156] == 1', [
        *WALK(58, 35, 'left', first='y'), SE('Player bump'), *[TURN(n, 'face_player', wait=False) for n in CREW], MV(DARO_A, [{'jump': [0, 0]}, 'turn_right']),
        P('DARO', 'smug', "Well, look who wandered off the leash! Didn't you fold in Lumen, orange jacket?"),
        N('Daro', "Heard some grey-coat kid flattened you on Sunbleach Flats too. Looking for a third beating?"),
        P('REID', 'angry', "Shut the hell up about Lumen and send your team out already!"),
        IF('setBattleRule("field", :VOLCANIC); setBattleRule("canLose"); TrainerBattle.start(:RADICAL_DARO, "Radical Squad", 2)', [], []),
        SE('Cries/STOUTLAND'), MV(STOUT, [{'opacity': 255}, 'dir_fix_on', 'right', 'dir_fix_off', 'turn_left']), {'wait': 6}, SE('Player jump'),
        *[MV(n, ['through_on', 'wait %d' % (5 * i), {'opacity': 255}, {'jump': [0, 2]}, 'turn_down'], wait=False) for i, n in enumerate(RIDGE)], {'waitmove': True}, TURN('player', 'up'),
        P('REID', 'panic', "Wait—there's six more on the ridge?! Stoutland—hold on—don't drop now—!"),
        SE('Anim/Psychic'), FLASH(210, 120, 230, 190, 14), SHAKE(3, 9, 16), *[MV(n, ['dir_fix_on', {'jump': [0, -1]}, 'dir_fix_off'], wait=False) for n in RIDGE + CREW], {'wait': 10},
        SE('Cries/GARDEVOIR'), SHOW(GARD, wait=False), MV(ILA_A, ['through_on', {'opacity': 255}, 'down 2', 'turn_left']),
        P('ILANA', 'neutral', "Step back. Your quarrel is not with a circuit runner."),
        P('DARO', 'angry', "Directorate fixer?! Tch—pull back, boys! We're not tangling with her Gardevoir in open ash!"),
        *[MV(n, ['through_on', 'wait %d' % (2 * i), {'speed': 5}, 'up 4', {'opacity': 0}], wait=False) for i, n in enumerate(CREW + RIDGE)], MV(DARO_A, ['through_on', {'speed': 5}, 'left 2', 'up 5', {'opacity': 0}]), TURN(ILA_A, 'face_player'), TURN('player', 'left'),
        P('REID', 'angry', "...I didn't ask for your help! You're the one who wrecked my team in Lumen—in front of my sister!"),
        P('ILANA', 'neutral', "I didn't wreck your team, Reid. I showed you the gap between enthusiasm and preparation."),
        N('Ilana', "And just now you stood down six armed radicals with an exhausted team without taking a step back."),
        TURN('player', 'right'), {'wait': 10},
        P('ILANA', 'happy', "Look at the road behind you. Crownhaven already picked \\PN as its favorite story."),
        N('Ilana', "Roman barely remembers your name. Meanwhile Mina's block in Lumen still flickers dark every midnight."),
        P('ILANA', 'neutral', "The Wardens hand out speeches and tin badges. Director Orin hands out power—and I deliver results."),
        MV(ILA_A, ['down', 'turn_right']), TURN('player', 'left'), {'wait': 6},                                                  # near enough to take it
        P('ILANA', 'happy', "Stop being \\PN's warm-up act, Reid. Take my hand, and come work where results actually matter."),
        CH(["Refuse Ilana — walk back to Cindervault alone",
            "Take Ilana's hand on the spot"],
           [refuse_branch, sign_branch], cancel=0),
    ])]

    inter7 = {'var': ['INTERLUDE_ACTIVE', 7]}
    t = strips('RB Reid ambush', [(58, y) for y in range(34, 38)], inter7, ambush)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev('RB Reid POV Start', (95, 35),
           page([]),
           page(reid_start, cond=inter7, trigger='autorun'),
           page(HIDE, cond={'self': 'A'})),
        ev('RB Daro (Ashmarch)', (56, 35), page([]), page(ambush, 'DARO', 'right', cond=inter7), page(HIDE, cond=AT(2))),
        ev('RB Ilana (Ashmarch)', (57, 32), page([]), page([], 'ILANA', 'down', cond=inter7, opacity=0), page(HIDE, cond=AT(2))),
        extra(GARD[3:], (58, 32), 'Followers/GARDEVOIR', 'down', inter7, AT(2), step=True), extra(STOUT[3:], (57, 36), 'Followers/STOUTLAND', 'left', inter7, AT(2), step=True),
        *[extra(n[3:], at, 'trainer_BLACKBELT', 'right', inter7, AT(2), hidden=False) for n, at in zip(CREW, ((56, 33), (56, 37)))],
        *[extra(n[3:], at, sp, 'down', inter7, AT(2)) for n, at, sp in zip(RIDGE, ((54, 30), (56, 30), (60, 30), (62, 30)), ('trainer_BLACKBELT', 'trainer_BURGLAR', 'trainer_BLACKBELT', 'trainer_BURGLAR'))],
    ] + t


# ---- 641: Lake Sallow — Travelling Octave #3 (Flareon Specialist) --------------------------------------------------
def lake_sallow():
    talk = [IF('pfm?(:rb_octave3_done)',
               [N('Octave Singer (Sulfur)', "Your Fire Stone is banked with our sixth voice. Keep the melody burning!")],
               [N('Octave Singer (Sulfur)', "Hear the sulfur pools hiss? Match my Flareon's ember-tempo on the basin!"),
                CH(['Accept the Sulfur test.', 'Later.'],
                   [[IF('Prismfall::Reboot.wild_pair([[:FLAREON, 51, 0]], :VOLCANIC)',
                        [N('Octave Singer (Sulfur)', "White-hot rhythm! I've banked a Fire Stone for the Octave's gift Eevee."),
                         S('Prismfall::Reboot.octave_bank(3, :FIRESTONE)'),
                         S('pfm_set(:rb_octave3_done)')],
                        [N('Octave Singer (Sulfur)', "Too much steam today—catch your breath by the reeds and try again.")])],
                    []], cancel=1)])]
    return [ev('RB Octave #3 (Sulfur)', (18, 27), page(talk, 'trainer_OCTAVE_SINGER', 'down'))]


def main():
    SL.patch('240_cindervault_forge.yaml', 240, cindervault(), tag=TAG)
    SL.patch('660_the_ashmarch.yaml', 660, ashmarch(), tag=TAG)
    SL.patch('641_lake_sallow.yaml', 641, lake_sallow(), tag=TAG)
    print('story_reboot_ch7: 240, 660, 641 patched cleanly')


if __name__ == '__main__':
    main()
