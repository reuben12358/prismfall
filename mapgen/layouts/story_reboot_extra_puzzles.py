#!/usr/bin/env python3
"""Story reboot layer: Entrance Doors & Rumour Plaques for the Six Optional Complex Puzzle Rooms (X1-X6).

Connects Maps 940..945 (built by mapgen/layouts/extra_puzzles.py, proved in mapgen/puzzles/extra.py)
onto their six host maps from design/PUZZLES_EXTRA.md:
  - 185 Lumen Spire -> 940 X6 The Lift Shafts    (Act I,   Eviolite)
  - 207 Mural Gallery -> 941 X3 The Shelf Ledger (Act II,  Ability Capsule)
  - 634 Wormwood Lea -> 942 X2 The Seven Crystals (Act II, 4 Mints)
  - 680 The Rootdeep -> 943 X1 The Twin Stones   (Act III, Leftovers)
  - 785 Darkglass Mine B1F -> 944 X4 The Cracked Glyph (Act IV, Ability Patch)
  - 841 Gloamwood Verge -> 945 X5 The Sliding Mural (Act V, Life Orb)

Every event is named "RB ..." (reboot saves only).

    python3 -I layouts/story_reboot_extra_puzzles.py
    python3 -I build.py 185 207 634 680 785 841 940 941 942 943 944 945 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import S, page, ev

TAG = 'reboot_extra_puzzles'


def _portal(name, at, sprite, prompt, to_map, to_x, to_y, to_dir=8):
    rb = (
        f'if pbConfirmMessage(_INTL("{prompt}"))\n'
        '  pbSEPlay("Door enter", 80, 100) rescue nil\n'
        '  pbFadeOutIn do\n'
        f'    $game_temp.player_new_map_id = {to_map}\n'
        f'    $game_temp.player_new_x = {to_x}\n'
        f'    $game_temp.player_new_y = {to_y}\n'
        f'    $game_temp.player_new_direction = {to_dir}\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'end'
    )
    return ev(name, at, page([]), page([S(rb)], sprite, 'down', cond={'switch': 195}))


def main():
    doors = [
        ('185_meridian_spire.yaml', 185,
         _portal('RB Service Shaft Door (X6)', (20, 8), 'pf_floor_hatch',
                 "A heavy hatch in the floor, marked 'SERVICE SHAFTS X6: LENS VAULT'. Climb down?", 940, 10, 22, 8)),
        ('207_electors_palace_mural_gallery.yaml', 207,
         _portal('RB Archive Door (X3)', (12, 8), 'pf_floor_hatch',
                 "A brass-bound hatch in the floor, marked 'THE SHELF LEDGER: ABILITY CAPSULE'. Climb down?", 941, 11, 16, 8)),
        ('634_wormwood_lea.yaml', 634,
         _portal('RB Crystal Hollow Cave (X2)', (58, 15), 'Object rock',
                 "A narrow fissure glowing with red, green, and blue crystal light ('THE SEVEN CRYSTALS'). Slip inside?", 942, 11, 18, 8)),
        ('680_the_rootdeep.yaml', 680,
         _portal('RB Chained Chamber Door (X1)', (51, 31), 'Object rock',
                 "Carved stone reads: 'What is bound moves as one, until the world holds one back.' Enter the Chained Chamber?", 943, 8, 14, 8)),
        ('785_darkglass_mine_b1f.yaml', 785,
         _portal('RB Glyph Gallery Arch (X4)', (30, 12), 'Object rock',
                 "A single unbroken glyph is etched beside a dark basalt doorway ('THE CRACKED GLYPH'). Enter?", 944, 12, 12, 8)),
        ('841_the_gloamwood_verge.yaml', 841,
         _portal('RB Mural Shrine Door (X5)', (48, 27), 'Object rock',
                 "A quiet moss-shrine bearing eight painted tiles around a single gap ('THE SLIDING MURAL'). Enter?", 945, 9, 14, 8)),
    ]
    for spec, mid, e in doors:
        SL.patch(spec, mid, [e], tag=TAG)
    print('story_reboot_extra_puzzles: 185, 207, 634, 680, 785, 841 patched cleanly (X1-X6 portals -> 940..945)')


if __name__ == '__main__':
    main()
