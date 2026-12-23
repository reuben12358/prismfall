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
from story_reboot_ch13 import SHAKE, FLASH, SHOW, GONE, BUBBLE, TURN, WALK, extra      # the stage business
from story_reboot_ch15 import NOT_RUIN, IS_RUIN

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


def fight(call, field='PRISM_ARENA', looks=''):
    # `looks`: another field's picture behind it. The road's fights are Mountain, whose picture is a meadow with a waterfall; this is Crownhaven
    return ('EliteBattle.set(:nextBattleBack, PrismfallEBDX.environment_for(:%s)) if defined?(PrismfallEBDX) && defined?(EliteBattle); ' % looks if looks else '') + 'setBattleRule("field", :%s); TrainerBattle.start(%s)' % (field, call)


# ---- 893: The Coronation Road — Hollis's final honorable stand / the Last Alliance of Wardens ------------------------
HOL, AST_G, JUN_G = ('RB %s (Eighteen Gates)' % n for n in ('Hollis', 'Astrid', 'Juno'))


def coronation_road():
    # He's alone in the arch, and he's doing his collar again (Ilsa, down the road, told him it was straight).
    canon = [
        *WALK(51, 16, 'up', first='x'), MV(HOL, [{'graphic': ['pose_HOLLIS', 0, 2, 1]}, 'wait 5', {'graphic': ['pose_HOLLIS', 0, 2, 3]}, 'wait 5', {'graphic': ['HOLLIS', 0, 2, 0]}]), {'wait': 8},
        P('HOLLIS', 'neutral', "Alone this time, \\PN. No emergency charter. No sirens. Just one soldier keeping an old promise to his Director."),
        P('HOLLIS', 'serious', "Ten years I stood between seven kingdoms and winter dark. I signed every ugly order so the lamps stayed lit."),
        TURN(HOL, 'up'), {'wait': 10},
        P('HOLLIS', 'serious', "Orin believes only a bound Jewel can keep Velmora standing. You believe Velmora can stand on its own."),
        TURN(HOL, 'face_player'),
        P('HOLLIS', 'neutral', "I won't hide behind paperwork today. If the Open Sky has steel behind its hope—show it to me here."),
        MV(HOL, ['down']), MV('player', ['dir_fix_on', 'down', 'dir_fix_off']),
        P('HOLLIS', 'serious', "Beat me at these gates—then win the Festival so every kingdom sees you earned the right to speak!"),
        IF(fight(':COMMANDER_HOLLIS, "Hollis", 3', 'MOUNTAIN', 'CITY'), [
            P('HOLLIS', 'deadpan', "...Clean victory. Not a single wasted turn, and not one move thrown out of anger."),
            {'wait': 10}, MV(HOL, ['through_on', 'up', 'left 2', 'turn_right', 'wait 6', {'graphic': ['pose_HOLLIS', 0, 2, 3]}]), {'wait': 14},   # out of your way, and a hand up
            SE('Ferry Foghorn'), SHAKE(2, 4, 24), MV(HOL, [{'graphic': ['HOLLIS', 0, 6, 0]}, 'face_player']),
            P('HOLLIS', 'happy', "The Eighteen Gates are open, Challenger. Go win the Festival—and prove an old soldier wrong."),
            SETV(1),
        ]),
    ]
    ruin = [
        IF('!pfm?(:rb_ch19_ruin_tag_done)', [
            *WALK(51, 17, 'up', first='x'), {'wait': 10}, SHAKE(1, 4, 30), MV(AST_G, ['down', 'turn_down'], wait=False), MV(HOL, ['down', 'turn_down']), {'wait': 8},
            P('HOLLIS', 'serious', "I spent ten years fighting Isenmar's shields—and today I'm proud to stand beside Captain Astrid against you."),
            P('ASTRID', 'angry', "You stole seven kingdoms' lifeblood and didn't even blink at the refugees burning on the dunes!"),
            MV(JUN_G, ['down', 'turn_down']),
            P('JUNO', 'sad', "...Please, \\PN. For the kid who stepped off Edda's ferry in Ferrow's Landing—stop right here!"),
            IF(fight(':COMMANDER_HOLLIS, "Hollis", 4, :CAPTAIN_ASTRID, "Astrid", 2', 'MOUNTAIN', 'CITY'), [
                S('pfm_set(:rb_ch19_ruin_tag_done)'),
                SE('Player bump'), MV(AST_G, ['dir_fix_on', 'left', 'dir_fix_off', 'turn_right'], wait=False), MV(HOL, ['dir_fix_on', 'up', 'dir_fix_off', 'turn_down']), TURN(JUN_G, 'left'),
                P('ASTRID', 'sad', "...Hold the arch, Juno... don't let them pass..."),
                MV(JUN_G, ['left', 'turn_down']),                                          # and she stands in the middle of it
                S('$player.heal_party'),
            ]),
        ]),
        IF('pfm?(:rb_ch19_ruin_tag_done)', [
            P('JUNO', 'angry', "You broke every road we walked together. If nobody else can stop you—then I have to try!"),
            IF(fight(':RIVAL_JUNO, "Juno", 8', 'MOUNTAIN', 'CITY'), [
                MV(JUN_G, ['through_on', 'dir_fix_on', 'up', 'right', 'dir_fix_off', {'graphic': ['kneel_JUNO', 0, 8, 0]}]), {'wait': 10},
                P('JUNO', 'sad', "...I'm sorry, Velmora..."),
                P('HOLLIS', 'deadpan', "...Gods help Crownhaven."),
                {'wait': 20}, MV('player', ['through_on', 'up 4', {'opacity': 0}]), *BLACK, SETV(1), S('$game_player.moveto(51, 13); $game_player.opacity = 255; $game_player.through = false'), *FADEIN,
            ]),
        ]),
    ]
    scene = [IF('$game_variables[168] == 0', [IF(RUIN, ruin, canon)])]
    t = strips('RB Eighteen Gates approach', [(x, 16) for x in (49, 50, 51, 52, 53, 54)], CH19, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev(HOL, (51, 14), page([]), page(scene, 'HOLLIS', 'down', cond=CH19), page(HIDE, cond=AT(1))),
        extra(AST_G[3:], (50, 14), 'ASTRID', 'down', CH19, AT(1), cond=IS_RUIN, hidden=False), extra(JUN_G[3:], (52, 14), 'JUNO', 'down', CH19, AT(1), cond=IS_RUIN, hidden=False),
        # where he stepped to, and he's still there on the way back
        ev('RB Hollis stood aside', (49, 14), page([]),
           page([{'comment': 'Condition: ' + NOT_RUIN}, P('HOLLIS', 'neutral', "Go on. I'm off duty."), N('Hollis', "I've been standing here trying to think what one does.")], 'HOLLIS', 'right', cond=AT(1)),
           page(HIDE, cond={'var': ['STORY_CHAPTER', 20]})),
    ] + t


# ---- 495: Processional Plaza — Harlan's eve bench (Canon) / Harlan & Zygarde Complete on the Basilica steps (Ruin) --
HAR_P, ZY_P, ZYC_P = 'RB Harlan (Processional Plaza)', 'RB Zygarde (Processional Plaza)', 'RB Zygarde whole (Processional Plaza)'


def processional_plaza():
    ruin = [IF(RUIN + ' && $game_variables[168] == 1', [
        *WALK(25, 17, 'up', first='x'), {'wait': 14}, TURN(HAR_P, 'down'), SE('Cries/ZYGARDE'), SHAKE(3, 5, 40), FLASH(90, 230, 130, 150, 16), SHOW(ZYC_P, slow=2), {'wait': 14},
        P('HARLAN', 'angry', "I wished you luck in Lumen, kid—and watched you throw every friend you had into the fire for power!"),
        P('HARLAN', 'sad', "Eighteen badges meant a promise to every town that trusted you. You turned them into a crowbar."),
        P('HARLAN', 'serious', "Zygarde is the Guardian of Order. Neither of us is letting you cross that threshold!"),
        IF(fight(':CHAMPION_HARLAN, "Harlan", 2'), [
            SE('Cries/ZYGARDE'), GONE(ZYC_P, slow=3), MV(HAR_P, ['through_on', 'dir_fix_on', 'left', 'dir_fix_off', 'turn_right']), {'wait': 8},
            P('HARLAN', 'sad', "...Zygarde... forgive me... I couldn't hold the door..."),
            SE('Door enter'), SHAKE(2, 3, 30), MV('player', ['through_on', 'up 3', {'opacity': 0}]), *BLACK, S('$game_player.moveto(25, 14); $game_player.opacity = 255; $game_player.through = false'),
        ] + TO_CHAPTER_20 + FADEIN),
    ])]
    eve = [IF('!' + RUIN, [
        SE('Cries/ZYGARDE'), MV(ZY_P, [{'jump': [0, 0]}, 'face_player']), {'wait': 8}, TURN(HAR_P, 'face_player'),
        P('HARLAN', 'happy', "Opening Day tomorrow. Twelve years wearing this coat, one Opening Day in all of it, and I still can't sleep the night before."),
        P('HARLAN', 'neutral', "Remember backstage in Lumen, \\PN? Three badges on your clip, ground humming under the city."),
        P('HARLAN', 'happy', "I hoped you'd make it to this plaza. Didn't expect you to bring half the continent's hope with you."),
        P('HARLAN', 'serious', "Whatever happens when that bell rings tomorrow—you already walked the road the right way."),
    ], ruin)]
    t = strips('RB Basilica steps (Ruin)', [(x, 17) for x in (23, 24, 25, 26)], AT(1), ruin)
    for e in t:
        e['pages'].append(page([], cond=AT(5), through=True))
    return [
        ev(HAR_P, (25, 15), page([]), page(eve, 'HARLAN', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
        extra(ZY_P[3:], (26, 15), 'Followers/ZYGARDE_1', 'down', AT(1), AT(2), cond=NOT_RUIN, hidden=False, step=True),
        extra(ZYC_P[3:], (25, 14), 'Followers/ZYGARDE', 'down', AT(1), AT(2), cond=IS_RUIN, step=True),
    ] + t


# ---- 491: Altar Stage — the Festival of Champions (Scene 19.2) --------------------------------------------------------
def festival():
    def next_round(n):
        return [S('$player.heal_party'), SETV(n)] + BLACK + [
            {'transfer': {'map': 491, 'x': 12, 'y': 17, 'dir': 'up'}}] + FADEIN

    r16 = [
        N('Narration', "ROUND OF SIXTEEN! Sunlight floods the Prism Arena as seven kingdoms' banners roar in the rafters."),
        IF('Prismfall::Tallies.outer_autonomy < 3', [
            N('Stadium Announcer', "Entering the south ring—Verdance's own Warden, JUNO HALE!"),
            P('JUNO', 'happy', "From Gossamer Wood's mossy paths all the way to Crownhaven's spotlights! Look at us, \\PN!"),
            P('JUNO', 'serious', "Whole orchard's watching on the crystal screens—so don't hold back a single move!"),
            IF(fight(':RIVAL_JUNO, "Juno", 95'), [
                P('JUNO', 'happy', "Ha! What a rush! Keep climbing, \\PN—I'll be screaming from the front row!"),
            ] + next_round(2)),
        ], [
            N('Stadium Announcer', "Entering the south ring under the Northern Charter—CAPTAIN ASTRID of Isenmar!"),
            P('ASTRID', 'happy', "If the outer kingdoms are writing the new charter, let's test the champion who'll sign it!"),
            P('ASTRID', 'serious', "No truce flags on this floor, \\PN! Show Crownhaven what survived the Glass Dunes!"),
            IF(fight(':CAPTAIN_ASTRID, "Astrid", 1'), [
                P('ASTRID', 'happy', "Ha! Good steel! Carry our banner all the way to Harlan's dais!"),
            ] + next_round(2)),
        ]),
    ]
    qf = [
        N('Narration', "QUARTERFINALS! The stadium floor thrums as the prism spotlights snap onto the center ring."),
        IF('Prismfall::Tallies.tessa_splits?', [
            N('Stadium Announcer', "From Ferrow's Landing and the Outer Resistance—challenger TESSA!"),
            IF('pf_chose?(:ch8_reids_bridge, :cover)', [P('TESSA', 'serious', "You broke my trust on that bridge, \\PN—so I'm not stepping aside for your tidy happy ending.")],
               [P('TESSA', 'serious', "You signed away two towns, \\PN, so I'm not stepping aside for your tidy happy ending.")]),
            P('TESSA', 'angry', "We started on the same salt road. Now prove your conviction can beat mine face-to-face!"),
            IF(fight(':RIVAL_TESSA, "Tessa", 95'), [
                P('TESSA', 'neutral', "...Alright. You didn't flinch once."),
                P('TESSA', 'serious', "We're still not even—but don't you dare waste that win before you reach Harlan."),
            ] + next_round(3)),
        ], [
            N('Stadium Announcer', "From Frostwick's snow-tracks—challenger MILA!"),
            IF('pf_chose?(:ch10_mila_split, :stop_solis)', [
                P('MILA', 'sad', "Orin's airships rebuilt Gran's roof while my town froze, \\PN... I can't just forget that."),
                P('MILA', 'serious', "I HAVE to know—right here in front of everyone—if your Open Sky is strong enough to hold!"),
                IF(fight(':RIVAL_MILA, "Mila", 95'), [
                    P('MILA', 'sad', "...Okay. Okay, I felt it in every turn you played."),
                    P('MILA', 'happy', "Go show Crownhaven what we're made of, \\PN. Frostwick's behind you!"),
                ] + next_round(3)),
            ], [
                P('MILA', 'happy', "Hear that racket in the upper stands?! Frostwick's whole sled-crew brought cowbells!"),
                P('MILA', 'serious', "We survived a blizzard, a flood, and an airship raid—now let's give 'em a storm to remember!"),
                IF(fight(':RIVAL_MILA, "Mila", 95'), [
                    P('MILA', 'happy', "WHOA—what a match! Go take the whole trophy, \\PN—drinks are on Frostwick!"),
                ] + next_round(3)),
            ]),
        ]),
    ]
    semi = [
        N('Narration', "SEMIFINALS! The crowd hushes to a razor edge as your oldest rival steps out of the tunnel."),
        IF('pf_chose?(:ch15_roman_deal, :clean)', [
            N('Stadium Announcer', "Undefeated across eighteen Gyms—challenger ROMAN!"),
            P('ROMAN', 'smug', "Told Orin I didn't need him clearing you out of my bracket. Rigged crowns are for amateurs."),
            P('ROMAN', 'serious', "Remember Lumen's morning after? I told you not to bring speeches—bring six real Pokémon."),
            P('ROMAN', 'smug', "Eighteen badges. Zero excuses, \\PN. Let's settle this!"),
            IF(fight(':RIVAL_ROMAN, "Roman", 95'), [
                N('Narration', "Roman recalls his ace without a word, pauses at the tunnel arch, and glances back once."),
                N('Narration', "He gives a single quiet nod of pure, unvarnished respect."),
                P('ROMAN', 'serious', "...Clean match. Six real Pokémon. Don't embarrass yourself against Harlan."),
            ] + next_round(4)),
        ], [
            N('Stadium Announcer', "From Ferrow's Landing—challenger REID!"),
            IF('pfm?(:sq_mina_lucky_charm)', [
                N('Narration', "Reid catches sight of Mina's spare lucky charm clipped to your bag. His shoulders soften."),
                P('REID', 'happy', "Mina really gave you her spare charm? ...Alright. Then let's settle this like ferried rookies."),
            ]),
            IF('pf_chose?(:ch8_reids_bridge, :turn_in)', [
                P('REID', 'serious', "Eighteen badges solo. Every bruise since the Ore-Bridge, carried on my own back."),
                P('REID', 'angry', "Didn't need your pity on that bridge, and I don't need it under these lights. Fight me!"),
                IF(fight(':RIVAL_REID, "Reid", 95'), [
                    N('Narration', "Reid stares at the sunlit marble for a long second—then exhales his first real smile since Lumen."),
                    P('REID', 'happy', "...Heh. Still half a step faster than me."),
                    P('REID', 'serious', "Don't waste it, \\PN. Go beat Harlan—for both of us."),
                ] + next_round(4)),
            ], [
                P('REID', 'happy', "Same two rookies from Ferrow's pier—except now all seven kingdoms are on their feet!"),
                P('REID', 'happy', "Mina's up in row three holding a sign she painted at two in the morning. Full power, \\PN!"),
                IF(fight(':RIVAL_REID, "Reid", 95'), [
                    P('REID', 'happy', "Best battle of my life! Go take that crown—and save me the first rematch!"),
                ] + next_round(4)),
            ]),
        ]),
    ]
    final = [
        N('Narration', "GRAND FINAL! The entire Prism Arena rises in a thunderous wave as Champion Harlan steps onto the dais."),
        SE('Cries/ZYGARDE'), {'wait': 12},
        IF('pf_chose?(:ch12_throne, :harlan) || pf_chose?(:ch12_throne, :plate)', [       # the pieces nobody could find
            P('HARLAN', 'shocked', "...Is that...? That's him. That's the rest of him! He's coming in over the seats!"),
            P('HARLAN', 'happy', "Every last one of you. Took you long enough."),
        ]),
        N('Narration', "Beside him, Zygarde surges in blazing emerald light into its full Complete Forme!"),
        P('HARLAN', 'happy', "Twelve years I held this floor waiting for a challenger who looked past the crown."),
        P('HARLAN', 'neutral', "Every road you walked—Saltmere, Frostwick, Underveil, the Glass Dunes—brought the whole region into these stands."),
        P('HARLAN', 'serious', "Orin is waiting directly beneath this floor the second the final bell rings."),
        P('HARLAN', 'serious', "Prove to every soul in Velmora that the Open Sky is strong enough to stand!"),
        IF(fight(':CHAMPION_HARLAN, "Harlan", 1'), [
            P('HARLAN', 'happy', "...Magnificent! Every single turn earned cleanly!"),
            P('HARLAN', 'happy', "Crownhaven, rise to your feet! Velmora has a new Champion—"),
            SE('Earth4'), SHAKE(8, 11, 30), {'wait': 10}, SE('Crash'), FLASH(255, 255, 255, 220, 10), MV('player', ['dir_fix_on', 'down', 'dir_fix_off']), SHAKE(8, 12, 40), S('Prismfall::FestivalStands.run'),
            *[x for _ in range(3) for x in (SE('Battle buzzer'), FLASH(220, 30, 40, 130, 14), {'wait': 14})],          # and that's the alarm, from underneath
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
           page([P('HARLAN', 'happy', "I'll be waiting at the end of the bracket, \\PN. Give Crownhaven a show.")], 'HARLAN', 'down', cond=AT(1)),
           page(HIDE, cond=AT(5))),
    ] + t


def main():
    SL.patch('893_the_coronation_road.yaml', 893, coronation_road(), tag=TAG)
    SL.patch('495_temple_arena_processional_plaza.yaml', 495, processional_plaza(), tag=TAG)
    SL.patch('491_temple_arena_altar_stage.yaml', 491, festival(), tag=TAG)
    print('story_reboot_ch19: 893, 495, 491 patched cleanly')


if __name__ == '__main__':
    main()
