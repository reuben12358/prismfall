#!/usr/bin/env python3
"""Story reboot layer: The Five Leaf-Marks & Hidden Path to Fernveil in Gossamer Wood (Map 524).

Implements Part I's discovery beat from design/FERNVEIL_NINJA_ARC.md:
  - Sealed Leaf Scroll at (44, 12) (visible after Gym 2, $player.badge_count >= 2)
  - 5 Leaf-Marked Silver-Birches across Gossamer Wood (524):
      1: (20, 12)  2: (33, 26)  3: (28, 42)  4: (23, 58)  5: (75, 74)
  - Hidden Bramble Footpath at (76, 58): barred until all 5 marks are read, then opens directly into
    Fernveil (Map 530, [18, 30], up)!

Every event is named "RB ..." (reboot saves only).

    python3 -I layouts/story_reboot_fernveil.py && python3 -I build.py 524 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import S, page, ev

TAG = 'reboot_fernveil'
AFTER_GYM2 = {'var': ['STORY_CHAPTER', 3]}


def gossamer_marks():
    scroll_rb = (
        'if $player && $player.badge_count < 2\n'
        '  pbMessage(_INTL("A weathered bit of bark is wedged into the hollow. Nothing else seems unusual yet."))\n'
        'else\n'
        '  found = (1..5).count { |i| pfm?(:"fv_mark_#{i}") }\n'
        '  if found >= 5\n'
        '    pbMessage(_INTL("Sealed Leaf Scroll: \'Five marks answered. Follow the eastern hollow past Woodward\'s path—the brambles part for those who read the leaves.\'"))\n'
        '  else\n'
        '    pbMessage(_INTL("A wax-sealed cedar scroll hangs from a silver-birch twig! Inside, neat brush-strokes read:"))\n'
        '    pbMessage(_INTL("\'To any traveller carrying two Badges: five leaf-marks are carved into Gossamer Wood\'s trees. Read all five, and the eastern bramble curtain will open onto Fernveil.\'"))\n'
        '    pbMessage(_INTL("(Leaf-marks found so far: {1} of 5.)", found))\n'
        '  end\n'
        'end'
    )

    mark_coords = [
        (1, (20, 12), "North-west canopy"),
        (2, (33, 26), "Upper bridle-path"),
        (3, (28, 42), "Central glade"),
        (4, (23, 58), "Lower fern-hollow"),
        (5, (75, 74), "South-east timberline"),
    ]

    path_rb = (
        'found = (1..5).count { |i| pfm?(:"fv_mark_#{i}") }\n'
        'if ($player && $player.badge_count >= 2 && found >= 5) || pfm?(:fv_welcomed)\n'
        '  pbSEPlay("Anim/HealBell", 80, 115) rescue nil\n'
        '  pbMessage(_INTL("The dense fern-brambles whisper apart, revealing a lantern-lit footpath beneath the canopy!"))\n'
        '  pbFadeOutIn do\n'
        '    $game_temp.player_new_map_id = 530\n'
        '    $game_temp.player_new_x = 18\n'
        '    $game_temp.player_new_y = 30\n'
        '    $game_temp.player_new_direction = 8\n'
        '    $scene.transfer_player\n'
        '  end\n'
        'elsif $player && $player.badge_count >= 2\n'
        '  pbMessage(_INTL("A thick curtain of woven ferns seals a narrow east hollow. Five small leaf-notches are scored into the trunk beside it ({1} of 5 marks read in Gossamer Wood).", found))\n'
        'else\n'
        '  pbMessage(_INTL("A tangle of thick ferns blocks a narrow gap in the eastern trees."))\n'
        'end'
    )

    out = [
        ev('RB Sealed Leaf Scroll', (44, 12), page([]),
           page([S(scroll_rb)], 'Object ball', 'down', cond=AFTER_GYM2)),
        ev('RB Hidden Path to Fernveil', (76, 58), page([]),
           page([S(path_rb)], 'Object rock', 'down', cond=AFTER_GYM2)),
    ]
    for idx, pos, place in mark_coords:
        m_rb = (
            f'if pfm?(:fv_mark_{idx})\n'
            f'  pbMessage(_INTL("Leaf-Mark #{idx} ({place}) — already traced into your notebook."))\n'
            'else\n'
            f'  pfm_set(:fv_mark_{idx})\n'
            '  pbSEPlay("Mining reveal", 80, 115) rescue nil\n'
            '  found = (1..5).count { |i| pfm?(:"fv_mark_#{i}") }\n'
            f'  pbMessage(_INTL("A crisp five-veined leaf is carved beneath the moss! (Leaf-Mark #{idx} — {{1}} of 5 found.)", found))\n'
            '  pbMessage(_INTL("All five leaf-marks read! A warm rustle drifts from the eastern fern-curtain!")) if found >= 5\n'
            'end'
        )
        out.append(ev(f'RB Leaf-Mark #{idx}', pos, page([]),
                      page([S(m_rb)], 'Object rock', 'down', cond=AFTER_GYM2)))
    return out


def main():
    SL.patch('524_gossamer_wood.yaml', 524, gossamer_marks(), tag=TAG)
    print('story_reboot_fernveil: 524 patched cleanly (Scroll, 5 Leaf-Marks, Hidden Path -> 530)')


if __name__ == '__main__':
    main()
