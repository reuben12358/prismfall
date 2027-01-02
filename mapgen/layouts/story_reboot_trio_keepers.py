#!/usr/bin/env python3
"""Story reboot, Act V / Ruin optional superboss gauntlet: The Three Keepers of the Triune Cairn (Map 890, Pilgrim's Rest).

Wires Claude's Prismfall::TrioGauntlet.run (plugins/Prismfall Bosses/125_TrioGauntlet.rb) and staging hook
:prismfall_trio_keeper (plugins/Prismfall Cutscenes/026_RebootStaging_Hooks.rb):
  - Keeper Vael (Knowledge — Uxie + Articuno, Raikou, Terrakion, Okidogi, Registeel / Ruin paradoxes) at (31, 10)
  - Keeper Mira (Emotion — Mesprit + Zapdos, Entei, Cobalion, Munkidori, Regice / Ruin paradoxes) at (33, 10)
  - Keeper Orson (Willpower — Azelf + Moltres, Suicune, Virizion, Fezandipiti, Regirock / Ruin paradoxes) at (35, 10)

Every event is named "RB ..." (reboot saves only) and appears from STORY_CHAPTER >= 19: they stand on a Chapter 19 map, and their teams are made for it.
Talking to any of the three Keepers opens the Trial of the Triune Cairn (three battles back to back, no healing
between on Standard/Hard; Casual heals). First victory awards the Ability Patch from TrioGauntlet.run plus 3x PP Max.

    python3 -I layouts/story_reboot_trio_keepers.py && python3 -I build.py 890 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import N, S, IF, CH, page, ev

TAG = 'reboot_trio_keepers'
CH19 = {'var': ['STORY_CHAPTER', 19]}
RUIN = 'Prismfall::TrioGauntlet.ruin?'


def keeper_talk(lead_name, lead_intro, lead_ruin):
    run_gauntlet = [
        IF('Prismfall::TrioGauntlet.run', [
            IF('!pfm?(:rb_trio_keepers_bonus)', [
                N('Keeper Orson', "Six trios met and answered without a step back. Take these along with our Patch—you earned every mark on the cairn."),
                S('pbReceiveItem(:PPMAX, 3)'),
                S('pfm_set(:rb_trio_keepers_bonus)'),
            ], [
                N(lead_name, "The cairn still remembers your name, Champion. Return whenever you want another three-stone trial."),
            ]),
        ], [
            N(lead_name, "Three stones do not yield lightly. Rest at the hostel below and climb back when your team is ready."),
        ]),
    ]
    intro = [
        IF('Prismfall::TrioGauntlet.done?', [
            N(lead_name, "You already answered the Triune Cairn once, \\PN. Care to face Knowledge, Emotion, and Willpower back to back again?"),
            CH(['Challenge the Three Keepers again', 'Not right now'], [run_gauntlet, [N(lead_name, "The wind up here is patient. We will be waiting.")]], cancel=1),
        ], [
            IF(RUIN, [
                N(lead_name, lead_ruin),
                N('Keeper Vael', "Three Keepers, back to back—Knowledge, Emotion, and Willpower. Six trios twisted by your wake: Galarian wings, ancient beasts, iron blades."),
                N('Keeper Mira', "No healing between the stones unless you walk the Casual road. Will you step into the Triune Cairn?"),
            ], [
                N(lead_name, lead_intro),
                N('Keeper Vael', "Three Keepers, back to back—Knowledge, Emotion, and Willpower. Between us stand six trios of the old world: birds, beasts, blades, retainers, titans, and the Lake."),
                N('Keeper Mira', "No healing between our three bouts unless you walk the Casual road. Beat all three in one climb and the cairn's hoard is yours."),
            ]),
            CH(['Face the Three Keepers (3-battle gauntlet)', 'Prepare first'], [run_gauntlet, [N(lead_name, "Wise. Pilgrim's Rest has a healer right down the steps.")]], cancel=1),
        ]),
    ]
    return intro


def keepers():
    return [
        ev('RB Keeper Vael (Knowledge)', (31, 10), page([]),
           page(keeper_talk(
               'Keeper Vael',
               "Welcome to the Triune Cairn, traveller. Every pillar of Velmora's old legends stands in threes.",
               "The air up here went cold the hour you took the Mind Plate. Even the old trios answered crooked."
           ), 'NPC 18', 'down', cond=CH19)),
        ev('RB Keeper Mira (Emotion)', (33, 10), page([]),
           page(keeper_talk(
               'Keeper Mira',
               "Most pilgrims stop at the hostel below and never climb to the eastern terrace. We test the ones who do.",
               "You walked all the way up here alone. Let's see if your heart is still beating under all that iron."
           ), 'NPC 13', 'down', cond=CH19)),
        ev('RB Keeper Orson (Willpower)', (35, 10), page([]),
           page(keeper_talk(
               'Keeper Orson',
               "If you're climbing toward Crownhaven's Eighteen Gates, prove you can weather three Keepers without catching your breath!",
               "Every Warden down the mountain tried to stop you. Now try three Keepers and eighteen legends in a row!"
           ), 'NPC 19', 'down', cond=CH19)),
    ]


def main():
    SL.patch('890_pilgrims_rest.yaml', 890, keepers(), tag=TAG)
    print('story_reboot_trio_keepers: 890 patched cleanly (3 Keepers of the Triune Cairn)')


if __name__ == '__main__':
    main()
