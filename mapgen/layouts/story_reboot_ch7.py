"""Story reboot, Chapter 7 "Embers on the Ashmarch": story/56_REBOOT_SCRIPT_CH7.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V156 RB_CH7_STEP, Cap 52, Brann Gym 7):
  0 Cindervault Forge Terraces (240): Brann vs Daro at Foundry Gate (RADICAL_DARO 1, Superheated)   -> 1 (Gym 7 opens)
  1 Cindervault Gym 7 (253, Brann): 053 sets :rb_ch7_gym_won -> exiting to 240 cuts to Playable POV #2 REID (Loadout 7)
  1 The Ashmarch (660): Playable POV #2 REID (Stoutland/Luxray/Floatzel/Mudsdale/Lycanroc Lv 49) vs RADICAL_DARO 2
    & Ilana's hand -> pf_interlude_end, return to 240                                               -> 2 (V102 = 8)

Side content:
  - Travelling Octave #3 (Flareon Specialist, Map 641 Lake Sallow) -> banks :FIRESTONE.

    python3 -I layouts/story_reboot_ch7.py && python3 -I build.py 240 660 641 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch7'
STEP = 'RB_CH7_STEP'
NAMES.update({'DARO': 'Daro', 'BRANN': 'Brann', 'REID': 'Reid', 'ILANA': 'Ilana'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH7_STEP >= n
CH7 = {'var': ['STORY_CHAPTER', 7]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]


# ---- 240: Cindervault — Foundry Gate vs Daro (7.1) & Post-Gym Cut to Reid POV (7.2) --------------------------------
def cindervault():
    gate_scene = [IF('$game_variables[156] == 0', [
        P('DARO', 'angry', "Lumen went dark, Brann! Crownhaven's bleeding our vents dry while Ashkaar freezes every winter!"),
        N('Daro', "Blow the Caldera intake now—let the Flame Plate shatter before Orin's thieves walk down here!"),
        P('BRANN', 'angry', "Use your head, Daro! Blow that vent and molten slag buries three hundred miners in the Slag Ward!"),
        P('DARO', 'angry', "Better buried free than chained to Zenith! Hey—you! Badge-clipper from Lumen! Get out of my way!"),
        IF('setBattleRule("field", :SUPERHEATED); TrainerBattle.start(:RADICAL_DARO, "Daro", 1)', [
            P('DARO', 'angry', "Tch... fine! Keep your precious foundry tonight, Brann!"),
            N('Daro', "We're taking the Ashmarch west—we'll see how tough your circuit kids are out in the ash!"),
            MV('RB Daro (Forge)', ['left', 'left', 'left', 'down', {'opacity': 0}]),
            P('BRANN', 'serious', "Good fight, kid. Daro's half-right about Crownhaven, and dead wrong about burning his own neighbors."),
            P('BRANN', 'happy', "The Flame Plate stays locked in my hearth. Step into Cindervault Gym when you're ready for Badge Seven!"),
            SETV(1),
        ]),
    ])]

    # Autorun when player steps out of Cindervault Gym 7 after earning Badge 7 (:rb_ch7_gym_won set by 053)
    cut_to_reid = [IF('pfm?(:rb_ch7_gym_won) && $game_variables[156] == 1 && !pf_interlude?', [
        P('BRANN', 'serious', "Wait, \\PN—a miner just ran in from the Ashmarch. A kid in a red scarf walked straight into Daro's ambush alone!"),
    ] + BLACK + [
        S('pfm_card(:PF_RB_REID_CARD, "SIDE STORY — THE ASHMARCH", "REID")'),
        S('pf_interlude_start(7)'),
        {'transfer': {'map': 660, 'x': 95, 'y': 35, 'dir': 'left'}},
    ])]

    gym_shut = [
        N('Foundry Guard', "Warden Brann's holding the south terrace against Ashkaar radicals right now!"),
        BACK,
    ]
    t = strips('RB Forge standoff', [(28, 36), (29, 36)], CH7, gate_scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev('RB Brann (Forge)', (28, 33), page([], 'BRANN', 'down'), page(gate_scene, 'BRANN', 'down', cond=CH7), page(HIDE, cond=AT(1))),
        ev('RB Daro (Forge)', (29, 34), page([]), page(gate_scene, 'DARO', 'up', cond=CH7), page(HIDE, cond=AT(1))),
        ev('RB Gym 7 gate', (21, 3), page(gym_shut, cond=CH7, trigger='touch', through=True), page([], cond=AT(1), through=True)),
        ev('RB Cut to Reid POV', (1, 1),
           page([]),
           page([{'comment': 'Condition: map_flag(:rb_ch7_gym_won)'}] + cut_to_reid, cond=AT(1), trigger='autorun'),
           page(HIDE, cond=AT(2))),
    ] + t


# ---- 660: The Ashmarch — Playable POV #2 REID (Loadout 7, Scene 7.2) -----------------------------------------------
def ashmarch():
    reid_start = FADEIN + [
        P('REID', 'serious', "Five badges behind \\PN. Swept by Ilana. Swept by Roman."),
        P('REID', 'angry', "If I clear Daro's ambush off the Ashmarch myself, nobody gets to call me dead weight again."),
        {'selfswitch': ['A', True]},
    ]
    ambush = [IF('pf_interlude?(7) && $game_variables[156] == 1', [
        P('DARO', 'smug', "Look who wandered off the leash! Didn't you lose in Lumen, kid?"),
        P('REID', 'angry', "Shut up and send 'em out!"),
        IF('setBattleRule("field", :SUPERHEATED); setBattleRule("canLose"); TrainerBattle.start(:RADICAL_DARO, "Radical Squad", 2)', [], []),
        P('REID', 'panic', "Wait—there's six more?! Stoutland, hold on—!"),
        SE('Anim/Psychic'), {'wait': 16},
        MV('RB Ilana (Ashmarch)', [{'opacity': 255}, 'down', 'down']),
        P('ILANA', 'neutral', "Leave him. Your fight isn't with a circuit runner."),
        P('DARO', 'angry', "Directorate fixer! Tch—pull back, boys! We're not tangling with her!"),
        MV('RB Daro (Ashmarch)', ['up', 'up', 'left', {'opacity': 0}]),
        P('REID', 'angry', "...I didn't ask for your help! You're the one who wrecked my team in Lumen!"),
        P('ILANA', 'neutral', "I tested your team in Lumen. And just now you held off three radicals alone without flinching."),
        P('ILANA', 'happy', "Look around, Reid. Crownhaven already picked \\PN as its favorite story."),
        N('Ilana', "If you're tired of being someone else's warm-up act, come work where results actually matter."),
        P('REID', 'sad', "...I'm not selling out my friends."),
        P('ILANA', 'neutral', "Nobody asked you to. Just think about who actually showed up on this road tonight."),
        MV('RB Ilana (Ashmarch)', ['up', 'up', {'opacity': 0}]),
    ] + BLACK + [
        S('pf_interlude_end'),
        SETV(2),
        {'var': ['STORY_CHAPTER', 8]},
        {'transfer': {'map': 240, 'x': 21, 'y': 5, 'dir': 'down'}},
    ] + FADEIN)]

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
    ] + t


# ---- 641: Lake Sallow — Travelling Octave #3 (Flareon Specialist) --------------------------------------------------
def lake_sallow():
    talk = [IF('pfm?(:rb_octave3_done)',
               [N('Octave Singer (Sulfur)', "Your Fire Stone is banked with our sixth voice. Keep the melody alive!")],
               [N('Octave Singer (Sulfur)', "Feel the sulfur steam? Match my Flareon's heat on the basin!"),
                CH(['Accept the Sulfur test.', 'Later.'],
                   [[IF('Prismfall::Reboot.wild_pair([[:FLAREON, 51, 0]], :SUPERHEATED)',
                        [N('Octave Singer (Sulfur)', "White-hot rhythm! I've banked a Fire Stone for the Octave's gift Eevee."),
                         S('Prismfall::Reboot.octave_bank(3, :FIRESTONE)'),
                         S('pfm_set(:rb_octave3_done)')],
                        [N('Octave Singer (Sulfur)', "Too much heat today—catch your breath and try again.")])],
                    []], cancel=1)])]
    return [ev('RB Octave #3 (Sulfur)', (18, 27), page(talk, 'OCTAVE_SINGER', 'down'))]


def main():
    SL.patch('240_cindervault_forge.yaml', 240, cindervault(), tag=TAG)
    SL.patch('660_the_ashmarch.yaml', 660, ashmarch(), tag=TAG)
    SL.patch('641_lake_sallow.yaml', 641, lake_sallow(), tag=TAG)
    print('story_reboot_ch7: 240, 660, 641 patched cleanly')


if __name__ == '__main__':
    main()
