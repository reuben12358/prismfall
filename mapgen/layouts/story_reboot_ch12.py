"""Story reboot, Chapter 12 "The Palace of Glass" (Act III Climax & Ruin PONR): story/61_REBOOT_SCRIPT_CH12.md.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V161 RB_CH12_STEP, Cap 70, Ilsa Gym 12):
  0 Lucent Gym 12 (354, Ilsa): badge hook in 053_StoryReboot.rb                                     -> 1
  1 Palace of Glass Veiled Throne (349): StageTableau("pf_stage_ch12_glass_palace"), Orin Unmasked
    vs Champion Harlan & Zygarde 50%, WARNING confirmation box, :ch12_ruin_ponr (:canon / :ruin),
    END OF ACT III card                                                                             -> 2 (V101=4, V102=13)

    python3 -I layouts/story_reboot_ch12.py && python3 -I build.py 340 349 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch12'
STEP = 'RB_CH12_STEP'
NAMES.update({'ILSA': 'Ilsa', 'HARLAN': 'Champion Harlan', 'ORIN': 'Director Orin', 'MILA': 'Mila'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH12_STEP >= n
CH12 = {'var': ['STORY_CHAPTER', 12]}


# ---- 340: Lucent — Ilsa Post-Gym Directive to Palace of Glass ------------------------------------------------------
def lucent():
    note = [
        P('ILSA', 'serious', "Hurry to the Palace of Glass, \\PN. Champion Harlan arrived ten minutes ago—and Director Orin walked right behind him without an escort."),
    ]
    return [
        ev('RB Ilsa (Palace Cue)', (34, 18),
           page([]),
           page(note, 'ILSA', 'down', cond=AT(1)),
           page(HIDE, cond=AT(2))),
    ]


# ---- 349: Palace of Glass - Veiled Throne — Act III Climax & Ruin Route PONR (Scene 12.2) --------------------------
def veiled_throne():
    canon_branch = [
        S('pf_choose(:ch12_ruin_ponr, :canon)'),
        P('ORIN', 'neutral', "Still choosing people over arithmetic, \\PN? Keep running south to Ossaria. The Crucible finishes either way."),
        MV('RB Orin (Throne)', ['up', 'up', {'opacity': 0}]),
        P('HARLAN', 'serious', "You saved Zygarde's core, kid..."),
        N('Champion Harlan', "Orin has the Mind Plate now. Take Antumbra Gate B south into Cragholm—stop his Crucible before he binds all seventeen!"),
        S('pfm_card(:PF_RB_ACT3_END, "END OF ACT III", "The Mandate & The Thaw")'),
    ]
    ruin_branch = [
        S('pf_choose(:ch12_ruin_ponr, :ruin)'),
        S('Prismfall.set_ruin_route(true) rescue ($game_switches[193] = true)'),
        P('HARLAN', 'shocked', "\\PN—?! What are you DOING?! That resonance will tear Velmora apart!"),
        P('ORIN', 'shocked', "...No. You're not trying to save them OR rebuild the Jewel. You want the throne for yourself!"),
        P('MILA', 'panic', "\\PN—stop! Drop the Plate—that's NOT you!"),
        S('pfm_card(:PF_RB_ACT3_RUIN, "END OF ACT III — RUIN", "The Hollow Jewel")'),
    ]

    climax = [IF('$game_variables[161] == 1', [
        S('Prismfall::StageTableau.show("pf_stage_ch12_glass_palace", 2.6)'),
        P('HARLAN', 'angry', "That's enough, Orin! Twelve years we held the balance without stripping a single town bare!"),
        P('ORIN', 'neutral', "Twelve years of watching the Plates bleed slower every winter, Harlan. You call that balance—I call it hospice care."),
        P('ORIN', 'serious', "I didn't come to argue. I came for the Mind Plate."),
        SE('Anim/HyperBeam'), {'wait': 20},
        P('HARLAN', 'shocked', "Zygarde—! No, its cells are splitting—!"),
        P('ORIN', 'neutral', "Even the Guardian of Order answers to the full Jewel. Step aside, old friend."),
        S('Prismfall::StageTableau.hide'),
        'WARNING: This is the ONLY Point of No Return for the Ruin Route ("The Hollow Jewel"). Seizing the Mind Plate permanently turns every rival, Warden, and Director Orin against you across Acts IV–V!',
        CH(["Pull Champion Harlan clear and retreat (Canon Path)",
            "Shatter both barriers and SEIZE the Mind Plate (RUIN ROUTE)"],
           [canon_branch, ruin_branch], cancel=0),
        SETV(2),
        {'var': ['STORY_ACT', 4]},
        {'var': ['STORY_CHAPTER', 13]},
    ])]

    t = strips('RB Throne climax', [(x, 18) for x in (12, 13, 14)], AT(1), climax)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev('RB Harlan (Throne)', (12, 14), page([]), page(climax, 'HARLAN', 'right', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Zygarde (Throne)', (11, 14), page([]), page([SE('Cries/ZYGARDE')], 'Followers/ZYGARDE', 'right', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Orin (Throne)', (14, 14), page([]), page(climax, 'ORIN', 'left', cond=AT(1)), page(HIDE, cond=AT(2))),
    ] + t


def main():
    SL.patch('340_lucent_athenaeum_quarter.yaml', 340, lucent(), tag=TAG)
    SL.patch('349_palace_veiled_throne.yaml', 349, veiled_throne(), tag=TAG)
    print('story_reboot_ch12: 340, 349 patched cleanly')


if __name__ == '__main__':
    main()
