#!/usr/bin/env python3
"""Story reboot post-game Crownhaven & Landmark replacements (Gemini, 2026-12-19).

Replaces the five retired old-story post-game events listed in 057_RebootOldStory.rb
(POSTGAME) with fresh Story Reboot Rev 2.1 dialogue & item rewards on reboot saves
(S195 REBOOT_ACT1 on), keeping exact coordinates and preserving the post-game
:ZYGARDECUBE award on Map 483.

Maps patched:
  - 483 Upper Crownhaven - Basilica Close:
      * RB Champion Herald (29, 28)
      * RB Zygarde Plinth (61, 16) — awards :ZYGARDECUBE in post-game (S160)
      * RB Harlan (Postgame) (60, 17)
  - 487 Accord Palace - Throne Room:
      * RB Council Chamberlain (14, 15)
  - 495 Temple-Arena - Processional Plaza:
      * RB Arena Herald (23, 23)
  - 746 Stormwatch Spire - Roof:
      * RB Tempest Altar (16, 7)

    python3 -I layouts/story_reboot_postgame_npcs.py && python3 -I build.py 483 487 495 746 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, SE, HIDE, page, ev, NAMES

TAG = 'reboot_postgame'
NAMES.update({'HARLAN': 'Champion Harlan'})
POSTGAME = {'switch': 160}


def basilica_close():
    herald_pre = [
        N('Festival Herald', "Crownhaven's bells are strung for the Festival of Champions. Eighteen Wardens, one open sky!"),
        N('Festival Herald', "Step east toward the Processional Plaza when you're ready to take your place on the bracket."),
    ]
    herald_post = [
        N('Festival Herald', "Hail Velmora's Champion, \\PN! Your League Level Cap is permanently unlocked to Level 100!"),
        N('Festival Herald', "Every Warden awaits a full-strength rematch, the Concordance Spire has opened its doors, and Fernveil's Master Board is buzzing with post-game trials!"),
    ]

    plinth_pre = [
        "A white-marble plinth overlooking the eastern clouds, carved with eighteen linked facets and a hollow crest.",
    ]
    plinth_post = [S(
        'if $game_switches[627]\n'
        '  pbMessage(_INTL("Harlan\'s Vigil Plinth — a ring of plain forged iron set into white stone, warm where the green Cell once rested."))\n'
        'else\n'
        '  pbMessage(_INTL("A plain ring of forged iron sits on the marble plinth—left by Champion Harlan after the Crucible fell quiet."))\n'
        '  pbMessage(_INTL("Resting inside the ring is a single glowing green Zygarde Cell, pulsing in slow, steady rhythm."))\n'
        '  pbMessage(_INTL("The Cell lifts off the stone and settles warmly against your palm in quiet recognition."))\n'
        '  pbReceiveItem(:ZYGARDECUBE) if GameData::Item.exists?(:ZYGARDECUBE)\n'
        '  $game_switches[627] = true\n'
        '  $game_variables[143] = 3 if $game_variables[143].to_i < 3\n'
        'end'
    )]

    harlan_post = [
        P('HARLAN', 'happy', "Quiet up here once the spotlights cool down, isn't it, \\PN?"),
        N('Champion Harlan', "Twelve years I watched this square wait for someone to keep the sky open without breaking the towns underneath."),
        P('HARLAN', 'neutral', "Zygarde's cells are resting easy across all seven kingdoms for the first time in a decade. Whatever road you walk next—you earned it."),
    ]

    return [
        ev('RB Champion Herald', (29, 28),
           page(herald_pre, 'NPC 14', 'down'),
           page(herald_post, 'NPC 14', 'down', cond=POSTGAME)),
        ev('RB Zygarde Plinth', (61, 16),
           page(plinth_pre),
           page(plinth_post, cond=POSTGAME)),
        ev('RB Harlan (Postgame)', (60, 17),
           page(HIDE),
           page(harlan_post, 'HARLAN', 'right', cond=POSTGAME)),
    ]


def throne_room():
    pre = [
        N('Council Chamberlain', "Welcome to the Accord Hall. Representatives from all seven kingdoms gather here between Festival heats."),
        N('Council Chamberlain', "Director Orin Vey's Emergency Mandate sits on the docket this week—half the seats haven't stopped arguing since Lumen."),
    ]
    post = [
        N('Council Chamberlain', "With the Crucible dismantled and the Mandate repealed, this chamber serves as an equal council for all seven kingdoms."),
        N('Council Chamberlain', "Elowen, Isenmar, Ashkaar, Ossaria, Nadir, Zenith, and Crownhaven—not one seat stands higher than another anymore."),
    ]
    return [
        ev('RB Council Chamberlain', (14, 15),
           page(pre, 'NPC 20', 'down'),
           page(post, 'NPC 20', 'down', cond=POSTGAME)),
    ]


def arena_plaza():
    pre = [
        N('Arena Herald', "Welcome to the Processional Plaza of the Temple-Arena! Eighteen Warden banners line the walk toward the Altar Stage."),
        N('Arena Herald', "Step north through the Grand Portal whenever you're ready for your Festival of Champions bouts!"),
    ]
    post = [
        N('Arena Herald', "The Directorate's Crucible clamps beneath the arena stand dark and dismantled at last."),
        N('Arena Herald', "Half of Crownhaven still walks out onto this plaza at sunset just to watch the open sky through the prism dome."),
    ]
    return [
        ev('RB Arena Herald', (23, 23),
           page(pre, 'NPC 20', 'down'),
           page(post, 'NPC 20', 'down', cond=POSTGAME)),
    ]


def stormwatch_roof():
    pre = [
        SE('Thunder9'),
        "STORMWATCH TEMPEST ALTAR — Heavy ozone crackles across the brass astrolabe. Far below the grating, storm-charged coils answer every lightning flash.",
        "An old carved plaque reads: 'IDEALS CHARGE THE SKY; ONLY ONE WHO HAS WALKED THE FESTIVAL MAY CALL THE DRAGON OF LIGHTNING.'",
    ]
    post = [
        SE('Cries/ZEKROM'),
        S('$game_screen.start_flash(Color.new(120, 180, 255, 200), 18)'),
        "STORMWATCH TEMPEST ALTAR — Blue lightning coils cleanly around the brass astrolabe! Zekrom's ideal answers the Champion of the Open Sky.",
    ]
    return [
        ev('RB Tempest Altar', (16, 7),
           page(pre),
           page(post, cond=POSTGAME)),
    ]


def main():
    SL.patch('483_upper_crownhaven_basilica_close.yaml', 483, basilica_close(), tag=TAG)
    SL.patch('487_accord_palace_throne_room.yaml', 487, throne_room(), tag=TAG)
    SL.patch('495_temple_arena_processional_plaza.yaml', 495, arena_plaza(), tag=TAG)
    SL.patch('746_stormwatch_spire_roof.yaml', 746, stormwatch_roof(), tag=TAG)
    print('story_reboot_postgame_npcs: 483, 487, 495, 746 patched cleanly')


if __name__ == '__main__':
    main()
