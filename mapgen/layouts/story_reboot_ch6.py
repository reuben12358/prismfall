"""Story reboot, Chapter 6 "The Bitter Runoff": story/55_REBOOT_SCRIPT_CH6.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V155 RB_CH6_STEP, Cap 48, Corvin Gym 6):
  0 Wormwood Lea (634): Juno J1 Field Proof (RIVAL_JUNO 6, canLose=true)                             -> 1
  1 Mirefen (220): Corvin, Maren & Vex lift-strike standoff (FIXER_VEX 3, Corrosive Mire)            -> 2
  2 Mirefen (220): Optional 3 Bone-Char Filter Towers (:sq_mirefen_filters_done) + :ch6_mirefen_strike -> 3 (Gym 6 opens)
  3 Mirefen Gym 6 (233, Corvin): badge hook in 053_StoryReboot.rb                                    -> 4 (V102 = 7)

    python3 -I layouts/story_reboot_ch6.py && python3 -I build.py 634 633 220 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch6'
STEP = 'RB_CH6_STEP'
NAMES.update({'JUNO': 'Juno', 'TESSA': 'Tessa', 'CORVIN': 'Corvin', 'MAREN': 'Maren', 'VEX': 'Vex'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH6_STEP >= n
CH6 = {'var': ['STORY_CHAPTER', 6]}


# ---- 634: Wormwood Lea — Juno J1 Field Proof (Scene 6.1) -----------------------------------------------------------
def wormwood_lea():
    win = [
        P('JUNO', 'happy', "Whoa—you didn't even blink at the marsh terrain! Corvin's gonna love fighting you."),
    ]
    lose = [
        P('JUNO', 'neutral', "Swamp slows everybody down at first! Let me patch your team up before Mirefen."),
        SE('Heal'), {'heal': True},
    ]
    scene = [IF('$game_variables[155] == 0', [
        P('JUNO', 'happy', "\\PN! Tessa! Look at this—Lumen's blackout surge dumped brass-sludge straight down the Gutterfall..."),
        P('JUNO', 'neutral', "...and right beside the dead Plate vein, wild moss and Surskit are ALREADY rebuilding the marsh!"),
        P('TESSA', 'shocked', "Wait—without a Plate powering it? Just on its own?"),
        P('JUNO', 'happy', "Slowly, yes! That proves Orin's half-truth wrong: Velmora doesn't die if the Plates rest!"),
        N('Juno', "Before you head into Mirefen—let me test how sharp your team got since Windfall Row!"),
        IF('setBattleRule("field", :SWAMP); setBattleRule("canLose"); TrainerBattle.start(:RIVAL_JUNO, "Juno", 6)',
           win, lose),
        P('JUNO', 'serious', "Careful down at the Mirefen lift-docks—Maren's Nadir crew is on strike and Vex was spotted sniffing around."),
        SETV(1),
    ])]
    t = strips('RB Juno J1 trigger', [(x, 28) for x in range(22, 27)], CH6, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev('RB Juno (Lea)', (24, 26), page([], 'JUNO', 'down'), page(scene, 'JUNO', 'down', cond=CH6), page(HIDE, cond=AT(1))),
    ] + t


# ---- 633: Gutterfall — Bone-Char Filter Tower #1 -------------------------------------------------------------------
def gutterfall():
    clear = [
        N('Bone-Char Filter Tower', "Thick brass-sludge and a territorial Garbodor clog the north intake grate!"),
        IF('Prismfall::Reboot.wild_pair([[:MUK, 45, 0], [:GARBODOR, 46, 0]], :CORROSIVE_MIRE)', [
            SE('Switch'),
            S('pfm_add(:sq_mirefen_filters)'),
            IF('pfm_count(:sq_mirefen_filters) >= 3', [
                S('pfm_set(:sq_mirefen_filters_done)'),
                S('pbReceiveItem(:BLACKSLUDGE)'),
                N('Filter Gauge', "All three Bone-Char Filter Towers are online! Corvin can broker the Third Road in Mirefen!"),
            ], [
                N('Filter Gauge', "Intake cleared! Clear the remaining clogged Filter Towers around Mirefen."),
            ]),
            {'selfswitch': ['A', True]},
        ]),
    ]
    return [
        ev('RB Filter Tower 1', (40, 86),
           page([]),
           page(clear, 'Followers/GARBODOR', 'down', cond=AT(2), step=True),
           page(HIDE, cond={'self': 'A'}),
           page(HIDE, cond=AT(3))),      # Claude 12-18: once the docks are called the towers are not a way to a Third Road
    ]


# ---- 220: Mirefen — Infirmary Standoff, Filter Towers #2/#3, Strike Choice, Gym Gate -------------------------------
def mirefen():
    standoff = [IF('$game_variables[155] == 1', [
        P('CORVIN', 'serious', "Keep your voices down—my patients are breathing Zenith's blackout runoff!"),
        P('MAREN', 'angry', 'And Zenith\'s "relief barges" come with Directorate inspectors counting every crate in Nadir!'),
        N('Maren', "My dockers aren't hauling a single barrel until Crownhaven signs clean-water rights!"),
        P('VEX', 'smug', "Real touching speech, Maren. Keep the lift locked all night—makes my job under the marsh way quieter."),
        P('CORVIN', 'angry', "Vex! Stay away from the marsh intakes—the Toxic Plate vein is holding the bog stable!"),
        P('VEX', 'smug', "Too late, doc! Let's see if Lumen's rookie can swim in poison!"),
        IF('setBattleRule("field", :CORROSIVE_MIRE); TrainerBattle.start(:FIXER_VEX, "Vex", 3)', [
            P('VEX', 'angry', "Tch! Fine—keep your stinking bog for an hour. Once the town splits, I walk right back in!"),
            MV('RB Vex (Mirefen)', ['down', 'down', 'left', 'left', {'opacity': 0}]),
            P('CORVIN', 'serious', "Thank you, \\PN. But Vex is right about one thing—if Maren and the Zenith convoy don't settle by dusk..."),
            N('Corvin', "...the runoff overwhelms the intake and the Toxic Plate fractures right into Orin's lap."),
            P('CORVIN', 'neutral', "If you clear the three clogged Bone-Char Filter Towers around Mirefen first, I can broker a Third Road."),
            N('Corvin', "Otherwise, come back to me when you're ready to call who gets the docks."),
            SETV(2),
        ]),
    ])]

    strike_branch = [
        S('pf_choose(:ch6_mirefen_strike, :strike)'),
        P('MAREN', 'happy', "You stood with the bottom floor when it counted, \\PN. Nadir doesn't forget a debt."),
        P('CORVIN', 'sad', "The docks hold—but while we argued, Vex's team tapped the south vein. The Toxic Plate is gone."),
        P('CORVIN', 'neutral', "My Gym doors are open at the east boardwalk. Step onto the mire and earn Badge Six!"),
        SETV(3),
    ]
    convoy_branch = [
        S('pf_choose(:ch6_mirefen_strike, :convoy)'),
        P('MAREN', 'angry', "Figures! Another Crownhaven badge-clipper signing away our lifts. Don't come begging in Underveil!"),
        P('CORVIN', 'sad', "The convoy flushed the marsh—and Directorate inspectors sealed the Toxic Plate into their crate."),
        P('CORVIN', 'neutral', "My Gym doors are open at the east boardwalk. Step onto the mire and earn Badge Six!"),
        SETV(3),
    ]
    third_branch = [
        S('pf_choose(:ch6_mirefen_strike, :third_road)'),
        P('CORVIN', 'happy', "The filter towers are running clean! Neither Zenith's inspectors nor Vex's raiders have a foothold left!"),
        P('MAREN', 'happy', "Huh. Clean water AND no Crownhaven collars? Alright, rookie—you earned Nadir's door-key too."),
        P('CORVIN', 'neutral', "My Gym doors are open at the east boardwalk. Step onto the mire and earn Badge Six!"),
        SETV(3),
    ]

    corvin_choice = [
        P('CORVIN', 'serious', "The tide's turning, \\PN. How do we break this deadlock?"),
        IF('pfm?(:sq_mirefen_filters_done)',
           [CH(["Open the Bone-Char Filter Towers",
                "Back Maren's dock strike",
                "Back Zenith's relief convoy",
                "Wait—I need a moment."],
               [third_branch, strike_branch, convoy_branch, []], cancel=3)],
           [CH(["Back Maren's dock strike",
                "Back Zenith's relief convoy",
                "Wait—I'll check the 3 Filter Towers first."],
               [strike_branch, convoy_branch,
                [P('CORVIN', 'neutral', "One intake is up at the Gutterfall lift; the other two sit along Mirefen's west and south wharves.")]],
               cancel=2)]),
    ]

    def mk_tower(idx, at):
        cmds = [
            N('Bone-Char Filter Tower', "Oily sludge and wild poison Pokémon are choking the bone-char intake!"),
            IF('Prismfall::Reboot.wild_pair([[:MUK, 46, 0], [:GARBODOR, 47, 0]], :CORROSIVE_MIRE)', [
                SE('Switch'),
                S('pfm_add(:sq_mirefen_filters)'),
                IF('pfm_count(:sq_mirefen_filters) >= 3', [
                    S('pfm_set(:sq_mirefen_filters_done)'),
                    S('pbReceiveItem(:BLACKSLUDGE)'),
                    N('Filter Gauge', "All three Bone-Char Filter Towers are online! Talk to Corvin to broker the Third Road!"),
                ], [
                    N('Filter Gauge', "Intake cleared! Clear the remaining clogged Filter Towers."),
                ]),
                {'selfswitch': ['A', True]},
            ]),
        ]
        return ev('RB Filter Tower %d' % idx, at,
                  page([]),
                  page(cmds, 'Followers/MUK', 'down', cond=AT(2), step=True),
                  page(HIDE, cond={'self': 'A'}),
                  page(HIDE, cond=AT(3)))   # Claude 12-18: after the choice a cleared tower said "talk to Corvin" for a road no longer on offer

    t = strips('RB Mirefen standoff', [(x, 14) for x in range(29, 34)], AT(1), standoff)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))

    gym_shut = [
        N('Gym Door Slate', "CORVIN MOTT — INFIRMARY DUTY. Settle the dock dispute outside the Infirmary first."),
        BACK,
    ]
    return [
        ev('RB Corvin (Infirmary)', (31, 13),
           page([], 'CORVIN', 'down'),
           page(standoff, 'CORVIN', 'down', cond=AT(1)),
           page(corvin_choice, 'CORVIN', 'down', cond=AT(2)),
           page(HIDE, cond=AT(3))),
        ev('RB Maren (Infirmary)', (28, 13),
           page([]),
           page(standoff, 'MAREN', 'right', cond=AT(1)),
           page([P('MAREN', 'angry', "Talk to Corvin when you're ready to choose a side, rookie.")], 'MAREN', 'right', cond=AT(2)),
           page(HIDE, cond=AT(3))),
        ev('RB Vex (Mirefen)', (34, 13),
           page([]),
           page(standoff, 'VEX', 'left', cond=AT(1)),
           page(HIDE, cond=AT(2))),
        mk_tower(2, (12, 22)),
        mk_tower(3, (25, 34)),
        ev('RB Gym door slate', (37, 31),
           page(gym_shut, cond=CH6, trigger='touch', through=True),
           page([], cond=AT(3), through=True)),
    ] + t


def main():
    SL.patch('634_wormwood_lea.yaml', 634, wormwood_lea(), tag=TAG)
    SL.patch('633_the_gutterfall.yaml', 633, gutterfall(), tag=TAG)
    SL.patch('220_mirefen.yaml', 220, mirefen(), tag=TAG)
    print('story_reboot_ch6: 634, 633, 220 patched cleanly')


if __name__ == '__main__':
    main()
