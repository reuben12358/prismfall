"""Story reboot, Chapter 19 "The Eighteen Gates & The Festival of Champions": story/68_REBOOT_SCRIPT_CH19.md on the maps
(+ the Ruin finale's first two beats, story/70_REBOOT_SCRIPT_RUIN_FINALE.md sections 1-2).

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V168 RB_CH19_STEP, Cap 95):
  0 The Coronation Road (893), before the Eighteen Gates: Canon: COMMANDER_HOLLIS 3 on :MOUNTAIN, his salute  -> 1
    Ruin: the Last Alliance of Wardens: double COMMANDER_HOLLIS 4 + CAPTAIN_ASTRID 2 (flagged), then
    RIVAL_JUNO 8                                                                                           -> 1
  1 Canon: the Festival of Champions (491 Altar Stage), Round of 16: RIVAL_JUNO 95 when outer autonomy < 3,
    else CAPTAIN_ASTRID 1                                                                                  -> 2
    Ruin: the Basilica steps (495): CHAMPION_HARLAN 2 on :PRISM_ARENA          -> 5 (STORY_CHAPTER 20, story_reboot_ch20)
  2 Quarterfinals: RIVAL_TESSA 95 when she split, else RIVAL_MILA 95 (sad when Frostwick fell alone)       -> 3
  3 Semifinals: Mina's charm beat; RIVAL_ROMAN 95 on a clean deal, else RIVAL_REID 95 (bitter on :turn_in)  -> 4
  4 Grand Final: CHAMPION_HARLAN 1 on :PRISM_ARENA -> the floor splits under the Altar Stage
                                                                                 -> 5 (STORY_CHAPTER 20, story_reboot_ch20)
  Every Festival win heals the party and walks you back to the Altar Stage's mouth for the next round.
  Optional eve beat (495, Canon): Harlan's quiet bench conversation.

    python3 -I layouts/story_reboot_ch19.py && python3 -I build.py 893 495 491 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch19'
STEP = 'RB_CH19_STEP'
NAMES.update({'HOLLIS': 'Commander Hollis', 'ASTRID': 'Captain Astrid', 'JUNO': 'Juno', 'HARLAN': 'Champion Harlan',
              'TESSA': 'Tessa', 'MILA': 'Mila', 'REID': 'Reid', 'ROMAN': 'Roman'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH19_STEP >= n
CH19 = {'var': ['STORY_CHAPTER', 19]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]
TO_CHAPTER_20 = [SETV(5), {'var': ['STORY_CHAPTER', 20]}]


def fight(call, field='PRISM_ARENA'):
    return 'setBattleRule("field", :%s); TrainerBattle.start(%s)' % (field, call)


# ---- 893: The Coronation Road — Hollis's final honorable stand / the Last Alliance of Wardens ------------------------
def coronation_road():
    canon = [
        N('Narration', "Commander Hollis stands alone in full formal coat before the Eighteen Gates Arch—no Mandate troopers behind him."),
        P('HOLLIS', 'neutral', "Alone this time, \\PN. No emergency charter. No troops. Just one soldier keeping a promise to his Director."),
        P('HOLLIS', 'serious', "Orin believes only a bound Jewel can keep Velmora standing. You believe Velmora can stand on its own."),
        P('HOLLIS', 'serious', "Beat me here—then go win the Festival so every kingdom sees you earned the right to speak!"),
        IF(fight(':COMMANDER_HOLLIS, "Hollis", 3', 'MOUNTAIN'), [
            P('HOLLIS', 'deadpan', "...Clean victory. Not a single wasted turn."),
            N('Narration', "Hollis steps cleanly aside and gives a sharp, genuine salute."),
            P('HOLLIS', 'happy', "The Eighteen Gates are open, Challenger. Win the Festival—and prove us wrong."),
            SETV(1),
        ]),
    ]
    ruin = [
        IF('!pfm?(:rb_ch19_ruin_tag_done)', [
            N('Narration', "Standing shoulder-to-shoulder beneath the Eighteen Gates Arch are three people who never agreed on anything until you: Commander Hollis, Captain Astrid, and Warden Juno."),
            P('HOLLIS', 'serious', "I spent ten years fighting Isenmar's shields—and today I'm honored to stand beside Captain Astrid against you, \\PN."),
            P('ASTRID', 'angry', "You stole seventeen kingdoms' lifeblood and didn't even blink at the refugees on the dunes!"),
            P('JUNO', 'sad', "...Please, \\PN. For the kid who stepped off the ferry in Ferrow's Landing—stop right here!"),
            IF(fight(':COMMANDER_HOLLIS, "Hollis", 4, :CAPTAIN_ASTRID, "Astrid", 2', 'MOUNTAIN'),
               [S('pfm_set(:rb_ch19_ruin_tag_done)'), S('$player.heal_party')]),
        ]),
        IF('pfm?(:rb_ch19_ruin_tag_done)', [
            IF(fight(':RIVAL_JUNO, "Juno", 8', 'MOUNTAIN'), [
                P('HOLLIS', 'deadpan', "...Gods help Crownhaven."),
                N('Narration', "You step through the Eighteen Gates alone."),
                SETV(1),
            ]),
        ]),
    ]
    scene = [IF('$game_variables[168] == 0', [IF(RUIN, ruin, canon)])]
    t = strips('RB Eighteen Gates approach', [(x, 16) for x in (49, 50, 51, 52, 53, 54)], CH19, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev('RB Hollis (Eighteen Gates)', (51, 14), page([]), page(scene, 'HOLLIS', 'down', cond=CH19), page(HIDE, cond=AT(1))),
    ] + t


# ---- 495: Processional Plaza — Harlan's eve bench (Canon) / Harlan & Zygarde Complete on the Basilica steps (Ruin) --
def processional_plaza():
    ruin = [IF(RUIN + ' && $game_variables[168] == 1', [
        N('Narration', "No Festival. No cheering crowd. Champion Harlan stands alone at the top of the marble steps."),
        P('HARLAN', 'angry', "I saved your life on my watch in Lumen, kid—and watched you throw every friend you had into the fire for power!"),
        P('HARLAN', 'serious', "Zygarde is the Guardian of Order. Neither of us is letting you cross that threshold!"),
        IF(fight(':CHAMPION_HARLAN, "Harlan", 2'), [
            P('HARLAN', 'sad', "...Zygarde... forgive me..."),
            N('Narration', "The Grand Portal swings open onto the silent, empty Prism Arena."),
        ] + TO_CHAPTER_20),
    ])]
    eve = [IF('!' + RUIN, [
        N('Narration', "Champion Harlan sits on the plaza bench, Zygarde's small cell form curled quietly at his boots."),
        P('HARLAN', 'happy', "Opening Day tomorrow. Twelve years, and I still can't sleep the night before."),
        P('HARLAN', 'serious', "Whatever happens on that floor, \\PN—you already walked the road the right way."),
    ], ruin)]
    t = strips('RB Basilica steps (Ruin)', [(x, 17) for x in (23, 24, 25, 26)], AT(1), ruin)
    for e in t:
        e['pages'].append(page([], cond=AT(5), through=True))
    return [
        ev('RB Harlan (Processional Plaza)', (25, 15), page([]), page(eve, 'HARLAN', 'down', cond=AT(1)), page(HIDE, cond=AT(5))),
    ] + t


# ---- 491: Altar Stage — the Festival of Champions (Scene 19.2) --------------------------------------------------------
def festival():
    def next_round(n):
        return [S('$player.heal_party'), SETV(n)] + BLACK + [
            {'transfer': {'map': 491, 'x': 12, 'y': 17, 'dir': 'up'}}] + FADEIN

    r16 = [
        N('Narration', "ROUND OF SIXTEEN. The Prism Arena's stands roar as your opponent steps onto the far ring."),
        IF('Prismfall::Tallies.outer_autonomy < 3', [
            P('JUNO', 'happy', "From Windfall Row all the way to Crownhaven's spotlights! Don't hold back a single move, \\PN!"),
            IF(fight(':RIVAL_JUNO, "Juno", 95'), next_round(2)),
        ], [
            P('ASTRID', 'happy', "If the outer kingdoms are writing the new charter, let's test the champion who'll sign it!"),
            IF(fight(':CAPTAIN_ASTRID, "Astrid", 1'), next_round(2)),
        ]),
    ]
    qf = [
        N('Narration', "QUARTERFINALS."),
        IF('Prismfall::Tallies.tessa_splits?', [
            P('TESSA', 'serious', "You broke my trust on that bridge, \\PN—so I'm not stepping aside for your happy ending. Show me who you really are!"),
            IF(fight(':RIVAL_TESSA, "Tessa", 95'), next_round(3)),
        ], [
            IF('pf_chose?(:ch10_mila_split, :stop_solis)',
               [P('MILA', 'sad', "Orin's airships rebuilt Gran's roof while my town froze, \\PN... I HAVE to know if your way is stronger!")],
               [P('MILA', 'happy', "Frostwick's whole sled-crew is yelling from the upper stands! Let's give 'em a storm to remember!")]),
            IF(fight(':RIVAL_MILA, "Mila", 95'), next_round(3)),
        ]),
    ]
    semi = [
        N('Narration', "SEMIFINALS."),
        IF('pf_chose?(:ch15_roman_deal, :clean)', [
            P('ROMAN', 'smug', "Told Orin I didn't need him clearing you out of my bracket. Eighteen badges—no excuses, \\PN. Let's settle this!"),
            IF(fight(':RIVAL_ROMAN, "Roman", 95'), [
                N('Narration', "Roman pauses at the tunnel arch and gives one quiet nod of pure respect."),
                P('ROMAN', 'serious', "...Clean match. Don't embarrass yourself against Harlan."),
            ] + next_round(4)),
        ], [
            IF('pfm?(:sq_mina_lucky_charm)',
               [P('REID', 'happy', "Mina really gave you her spare charm? ...Alright. Then let's settle this like ferried rookies.")]),
            IF('pf_chose?(:ch8_reids_bridge, :turn_in)', [
                P('REID', 'serious', "Eighteen badges solo. Didn't need your pity on the bridge, don't need it now. Fight me!"),
                IF(fight(':RIVAL_REID, "Reid", 95'), [
                    N('Narration', "Reid finally exhales a tiny, genuine smile for the first time since Act II."),
                    P('REID', 'happy', "...Heh. Still half a step faster than me. Go beat Harlan, \\PN."),
                ] + next_round(4)),
            ], [
                P('REID', 'happy', "Same pier, same two rookies—except now all seven kingdoms are watching! Full power, \\PN!"),
                IF(fight(':RIVAL_REID, "Reid", 95'), next_round(4)),
            ]),
        ]),
    ]
    final = [
        N('Narration', "GRAND FINAL. Champion Harlan steps onto the sunlit dais as his Zygarde surges into its full emerald Complete Forme!"),
        P('HARLAN', 'happy', "Twelve years I held this floor waiting for a challenger who saw past the crown."),
        P('HARLAN', 'serious', "Orin is waiting under this arena the second this bell rings. Prove to every soul in Velmora that the Open Sky is strong enough to stand!"),
        IF(fight(':CHAMPION_HARLAN, "Harlan", 1'), [
            P('HARLAN', 'happy', "...Magnificent! Velmora has a new Champion—"),
            SE('Earth4'), {'wait': 6},
            N('Narration', "A blinding fracture splits the Altar Stage floor! Crimson sirens blare as Dr. Solis triggers the Crucible vault beneath the Prism Arena!"),
            S('$player.heal_party'),
        ] + TO_CHAPTER_20),
    ]
    scene = [IF('!' + RUIN, [
        IF('$game_variables[168] == 1', r16),
        IF('$game_variables[168] == 2', qf),
        IF('$game_variables[168] == 3', semi),
        IF('$game_variables[168] == 4', final),
    ])]
    t = strips('RB Festival ring', [(x, 16) for x in (11, 12, 13)], AT(1), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(5), through=True))
    return [
        ev('RB Harlan (Festival dais)', (12, 13), page([]),
           page([P('HARLAN', 'happy', "I'll be waiting at the end of the bracket, \\PN.")], 'HARLAN', 'down', cond=AT(1)),
           page(HIDE, cond=AT(5))),
    ] + t


def main():
    SL.patch('893_the_coronation_road.yaml', 893, coronation_road(), tag=TAG)
    SL.patch('495_temple_arena_processional_plaza.yaml', 495, processional_plaza(), tag=TAG)
    SL.patch('491_temple_arena_altar_stage.yaml', 491, festival(), tag=TAG)
    print('story_reboot_ch19: 893, 495, 491 patched cleanly')


if __name__ == '__main__':
    main()
