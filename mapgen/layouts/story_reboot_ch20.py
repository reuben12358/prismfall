"""Story reboot, Chapter 20 "The Bound Jewel & The Open Sky": story/69_REBOOT_SCRIPT_CH20.md (Canon) and the Ruin finale
story/70_REBOOT_SCRIPT_RUIN_FINALE.md sections 3-4, on the Altar Stage (491).

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

One autorun (STORY_CHAPTER >= 20, V169 RB_CH20_STEP == 0) runs the whole finale; every fight that is won sets a flag,
so a blackout (which carries you off the Altar Stage) replays only what's left when you walk back in.
  Canon:
    20.1 Dr. Solis's overload; Magnus's relay sabotage when :ch15_roman_deal is :clean
         (:magnus_crucible_weakened); the tag battle with Prismfall::Reboot.finale_partner beside you vs DOCTOR_SOLIS 2
         + FIXER_ILANA 4 on :PRISM_ARENA                                                       (:rb_ch20_tag_done)
         or, when all three towns turned out, you never lied for Reid and Astrid respects you (EarnedEnding.door_open?), send your
         partner up to clear the stands (:ch20_door :alone) and take DOCTOR_SOLIS 3 and then FIXER_ILANA 5, four each, no rest
         between: the four she had with her in Lumen's vault, grown up
    20.2 Orin's offer -> :ch20_seat (:accept -> Earned Game Over :GO_RB_GILDED_SEAT / :refuse ->
         DIRECTOR_ORIN 1)                                                                     (:rb_ch20_orin_done)
    20.3 StageTableau "pf_stage_ch20_prism_finale" -> The Eighteen (Prismfall::Eighteen.battle) ->
         the ending you earned (Prismfall::EarnedEnding.kind, Core 099: who you became. Until 2026-12-27 it was a menu)
         -> its ending card -> tailored epilogue (:rb_finale_clear)                                            -> 1
  Ruin: the Desperate Alliance: double RIVAL_TESSA 4 + RIVAL_MILA 4, double RIVAL_REID 6 + RIVAL_ROMAN 6,
    DIRECTOR_ORIN 2 -> the Hollow Jewel: The Eighteen -> RUIN ENDING card (:ruin_ending_clear)                 -> 1

No narration boxes (Claude, 2026-12-23): what the script tells in brackets happens on the map. The seventeen Plates come up out of the ring's
pylons and are moved about by plugins/Prismfall Core/090_SeventeenPlates.rb (pf_plates), the eighteen stand on the floor in front of you, and
the epilogue is played at Ferrow's Landing (100), on Tessa's porch and at the end of the pier, where you're left standing. The endings are v8's
(CANON.md section 3), and what you do in them is Gemini's Chapter 20 (SCRIPTBOOK D, 2026-12-27): a hand on the Cradle, an empty Ball on the
bare pylon, or the switch. Before the Eighteen somebody beside you counts the Plates, once.

    python3 -I layouts/story_reboot_ch20.py && python3 -I build.py 491 100 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHAKE, FLASH, SHOW, GONE, BUBBLE, TURN, WALK, extra      # the stage business
from story_reboot_ch15 import SOFT

TAG = 'reboot_ch20'
STEP = 'RB_CH20_STEP'
NAMES.update({'SOLIS': 'Dr. Solis', 'MAGNUS': 'Magnus', 'ILANA': 'Ilana', 'ORIN': 'Director Orin', 'REID': 'Reid',
              'TESSA': 'Tessa', 'MILA': 'Mila', 'ROMAN': 'Roman', 'JUNO': 'Juno', 'HARLAN': 'Champion Harlan'})
RUIN = 'Prismfall::Tallies.ruin?'
ALONE = 'pf_chose?(:ch20_door, :alone)'       # the Eighteenth Door: you sent them up to the stands
EMPTY = 'Prismfall::EarnedEnding.empty_ring?'  # none of the three towns turned out for you
BESIDE = 'Prismfall::Reboot.finale_partner[0] == :RIVAL_%s'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH20_STEP >= n
CH20 = {'var': ['STORY_CHAPTER', 20]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]
ARENA = 'setBattleRule("field", :PRISM_ARENA); '
HEAL = S('$player.heal_party')
ROADS = [S('pf_credits_roll'), {'wait': 6}, S('pf_roads_not_taken')]      # Core 102, who made it; Core 100, the road you took, and the shape of the ones you didn't


def PLATES(what, *args): return S('pf_plates(:%s%s)' % (what, ''.join(', %s' % a for a in args)))


def ending(card, flag):
    return [S('pfm_set(:%s)' % flag), S('pfm_card(:%s, "%s")' % (card, card.replace('PF_RB_ENDING_', '').replace('_', ' ')))]


def PUT(name, x, y, d='down'):
    """somebody the scene needs, where it needs them (it may be starting again after a loss)"""
    return S('e = pfm_event("%s")\nif e\n  e.moveto(%d, %d)\n  e.direction = %d\n  e.opacity = 255\nend' % (name, x, y, {'down': 2, 'left': 4, 'right': 6, 'up': 8}[d]))


# Who's on the stage. You stand on the ring's middle, (12, 12), and the machine is all round you.
SOL, ILA, ORI, PAR = 'RB Solis (Crucible)', 'RB Ilana (Crucible)', 'RB Orin (Crucible)', 'RB Partner (Crucible)'
HAR, ZYG = 'RB Harlan (Crucible)', 'RB Zygarde (Crucible)'
SWE, BALL = ('RB Swellow 1 (Crucible)', 'RB Swellow 2 (Crucible)'), 'RB Ball (Crucible)'
R_ORI, R_REI, R_TES, R_MIL, R_ROM = ('RB %s (Ruin plinth)' % n for n in ('Orin', 'Reid', 'Tessa', 'Mila', 'Roman'))
MARK = WALK(12, 12, 'up', first='x')


def UP_TO(name, x, y, start=17, look=''):
    """somebody up the aisle to (x, y): from its foot if they aren't here yet, from where they stand if they are"""
    return S('e = pfm_event("%s")\nif e\n%s  e.moveto(%d, %d) if e.opacity == 0\n  r = [PBMoveRoute::THROUGH_ON, PBMoveRoute::OPACITY, 255, PBMoveRoute::CHANGE_SPEED, 3]\n'
             '  [e.y - %d, 0].max.times { r.push(PBMoveRoute::UP) }\n  pbMoveRoute(e, r + [PBMoveRoute::TURN_UP])\nend' % (name, look, x, start, y))


AS_PARTNER = '  e.character_name = Prismfall::Reboot.finale_partner[0].to_s.sub("RIVAL_", "")\n'


# ---- Canon -----------------------------------------------------------------------------------------------------------
# Orin's forty years, step 4 of 4 (PF-78, SCRIPTBOOK 2.4 as rewritten in REVIEW 94; Gemini's words): he owns why, in his own words, and doesn't go
# through the paperwork again. One list: a line for this step is added here.
OWNS_IT = [
    P('ORIN', 'sad', "Forty winters ago, Zenith froze while the Council argued. I didn't wait for another vote."),
    N('Director Orin', "Twelve years the Jewel bled because of my hand. I won't let seven kingdoms pay my debt."),
    N('Director Orin', "Ashkaar and Isenmar buried their young over shrinking miracles. That ends tonight."),
]


def canon():
    spent = lambda back: [
             MV(SOL, ['dir_fix_on', back, 'dir_fix_off', 'turn_left', 'wait 4', 'turn_right']),
             P('SOLIS', 'shocked', "...Output zero. Impossible—even the Prism Arena resonance couldn't hold them...")]
    # they go, and so does whoever fought beside you
    out = lambda: [
           S('pfm_set(:rb_ch20_tag_done)'),
           MV(ILA, ['up', 'turn_left']),
           P('ILANA', 'sad', "...Step back, Doctor. They earned the right to speak to Orin alone."),
           MV(SOL, ['through_on', 'left 5', 'down 5', {'opacity': 120}, 'down', {'opacity': 0}], wait=False), MV(ILA, ['through_on', 'left 5', 'down 5', {'opacity': 120}, 'down', {'opacity': 0}], wait=False),
           {'wait': 20}, IF(ALONE, [], [MV(PAR, ['face_player', 'wait 6', {'speed': 4}, 'down', 'right', 'down 4', {'opacity': 120}, 'down', {'opacity': 0}], wait=False)]), {'waitmove': True},
           HEAL]
    tag = [IF('!pfm?(:rb_ch20_tag_done)', [
        PUT(SOL, 12, 8), PUT(ILA, 13, 7), *MARK, {'wait': 6},
        SHAKE(3, 8, 30), SE('Earth4'), PLATES('rise'), {'wait': 6},
        MV(SOL, ['turn_left', 'wait 6', 'turn_right', 'wait 6', 'turn_down']),                                # she counts them in
        P('SOLIS', 'serious', "It never mattered who was hiding them. Once the core calls, every Plate in Velmora comes. All seventeen!"),
        P('SOLIS', 'serious', "All Crucible conduits hot! Containment rings locked! Initiating secondary overload—"),
        SE('PC close'), {'wait': 8},
        IF('pf_chose?(:ch15_roman_deal, :clean)', [
            PLATES('cut'), SHAKE(2, 6, 16), BUBBLE(SOL, 3), MV(SOL, ['turn_left', 'wait 3', 'turn_right', 'wait 3', 'turn_up', 'wait 4', 'turn_down']),
            P('SOLIS', 'shocked', "Damn it—who cut the Cogsworth secondary bypass?! My thermal ceiling just halved!"),
            SE('PC access'), {'wait': 8}, MV(ILA, ['turn_up'], wait=False), MV('player', ['turn_right', 'wait 4', 'turn_up']),       # over the loudspeakers
            P('MAGNUS', 'smug', "Check page four of my own blueprints, Doctor! Told your fixer I'd handle my own relays!"),
            P('MAGNUS', 'happy', "Stadium safety shields are locked up tight, \\PN! Go wreck that machine for Cogsworth!"),
            SE('PC close'), TURN(ILA, 'down'),
            S('pfm_set(:magnus_crucible_weakened)'),
        ]),
        # whoever's beside you came down over the front row
        S('e = pfm_event("%s")\nif e\n  e.character_name = Prismfall::Reboot.finale_partner[0].to_s.sub("RIVAL_", "")\n  e.moveto(9, 16)\n  e.opacity = 255\nend' % PAR),
        SE('Player jump'), MV(PAR, ['through_on', {'speed': 5}, {'jump': [0, -1]}, 'up 3', 'right 2', 'turn_up']), MV('player', ['turn_left', 'wait 6', 'turn_up']),
        # v8's 1E. Three towns' worth of people came for you, so there are hands enough to clear the stands, if you can spare the one
        # beside you. Nobody asks: they look round at the front rows, and back at you.
        IF('Prismfall::EarnedEnding.door_open?', [
            SHAKE(3, 8, 20), SE('Earth4'), MV(PAR, ['turn_down', 'wait 14']), BUBBLE(PAR, 3), MV(PAR, ['turn_up', 'wait 6', 'turn_right']), MV('player', ['turn_left', 'wait 6']),
            CH(["Stay on my flank. We break both of them here.", "Three towns are waiting out there. Lead them out. I'll hold here."],
               [[S('pf_choose(:ch20_door, :together)')],
                [S('pf_choose(:ch20_door, :alone)'), MV(PAR, ['through_on', 'wait 8', {'jump': [0, 0]}, 'wait 6', {'speed': 5}, 'left 2', 'down 3', {'jump': [0, 1]}, 'down 2', {'opacity': 0}])]], cancel=0),
            MV('player', ['turn_up']),
        ], [S('pf_choose(:ch20_door, :together)')]),
        IF(ALONE, [
            MV(SOL, ['turn_down', 'wait 6', 'down']),
            P('SOLIS', 'serious', "Sending your backup to herd civilians? Brave math. Dropping governors, full output!"),
            IF(ARENA + 'TrainerBattle.start(:DOCTOR_SOLIS, "Dr. Solis", 3)', [
                *spent('up 2'),
                MV(ILA, ['down', 'turn_down', 'wait 6']),                                                                                          # and no rest between
                P('ILANA', 'serious', "One last wall before Director Orin, Champion. No tricks left—just the finish line."),
                IF(ARENA + 'TrainerBattle.start(:FIXER_ILANA, "Ilana", 5)', out()),
            ]),
        ], [
            MV(ILA, ['down', 'turn_down']),                                                                      # and she steps up next to the Doctor
            P('ILANA', 'serious', "One last wall before Director Orin, Champion. No tricks left—just the finish line."),
            TURN(ILA, 'left'), TURN(SOL, 'right', wait=False),
            P('SOLIS', 'serious', "Five minutes, Ilana. Keep the rookies off my console while it vents."),
            P('ILANA', 'deadpan', "You said five minutes in Ironreach. That cost me two coats."),
            TURN(ILA, 'down', wait=False), TURN(SOL, 'down'),
            IF(BESIDE % 'REID', [P('REID', 'happy', "Great! Sounds like nobody's insured down here either. Ready, \\PN?")], [
                IF(BESIDE % 'ROMAN', [P('ROMAN', 'deadpan', "Bill Orin for the third coat. Ready, \\PN?")], [               # these three are mine, for Gemini to look at
                    IF(BESIDE % 'TESSA', [P('TESSA', 'smug', "I've read your lab notes, Doctor. You round up. Ready, \\PN?")],
                       [P('MILA', 'happy', "My gran's kettle is louder than that machine! Ready, \\PN?")])])]),
            P('SOLIS', 'happy', "Delightful. Fresh variables, right on schedule."),
            IF(ARENA.strip() + ' Prismfall::Reboot.partner_battle(Prismfall::Reboot.finale_partner, :DOCTOR_SOLIS, "Dr. Solis", 2, :FIXER_ILANA, "Ilana", 4)', spent('up') + out()),
        ]),
    ])]
    offer = [IF('pfm?(:rb_ch20_tag_done) && !pf_chose?(:ch20_seat, :refuse)', [
        *MARK, IF('!Prismfall::SeventeenPlates.on?', [PLATES('there')]),
        S('e = pfm_event("%s")\nif e\n  e.moveto(12, 6)\n  e.opacity = 0\nend' % ORI), SHOW(ORI, slow=2), MV(ORI, ['through_on', {'speed': 3}, 'down 3', 'turn_down']), {'wait': 10},       # out from behind the altar, in no hurry
        P('ORIN', 'neutral', "Congratulations, Champion \\PN. You survived every trial I set—and proved your heart on every road."),
        P('ORIN', 'sad', "Before we raise a single Poké Ball, hear me once without a Directorate mask."),
        TURN(ORI, 'left'), {'wait': 6},
        *OWNS_IT,
        MV(ORI, ['turn_down', 'wait 4', 'down']),
        P('ORIN', 'happy', "Take the seat beside me, \\PN. Bind the Jewel: no dead tides, no freezing roofs."),
        N('Director Orin', "Your nerve, my discipline. Seven kingdoms kept warm forever."),
        CH(["Refuse Orin's seat. Let Velmora answer for itself.", "Accept Director Orin Vey's Gilded Seat"],
           [[S('pf_choose(:ch20_seat, :refuse)')],
            [S('pf_choose(:ch20_seat, :accept)'), MV('player', ['up']), PLATES('slam'), FLASH(255, 240, 200, 230, 14), PLATES('off'), S('Prismfall.game_over(:GO_RB_GILDED_SEAT)')]], cancel=0),
    ])]
    orin = [IF('pf_chose?(:ch20_seat, :refuse) && !pfm?(:rb_ch20_orin_done)', [
        *MARK, IF('!Prismfall::SeventeenPlates.on?', [PLATES('there')]), PUT(ORI, 12, 10),
        P('ORIN', 'happy', "...I knew you'd say that. And a quiet part of me is glad you did."),
        MV(ORI, ['up', 'up', 'turn_down']), {'wait': 4},
        P('ORIN', 'serious', "Then let there be no regrets between us, Champion."),
        P('ORIN', 'serious', "Come—show me whether seven ordinary kingdoms can outlast a god's miracle!"),
        IF(ARENA + 'TrainerBattle.start(:DIRECTOR_ORIN, "Orin", 1)', [
            S('pfm_set(:rb_ch20_orin_done)'),
            P('ORIN', 'sad', "...Even twelve years of my finest work falls short of what you built on the road."),
            P('ORIN', 'neutral', "You didn't just win eighteen badges, \\PN. You reminded Velmora it can walk without a leash."),
            MV(ORI, [{'speed': 3}, 'up', 'turn_up', 'wait 10']), PLATES('let_go'), {'wait': 14}, TURN(ORI, 'down'), {'wait': 10},            # he lets go of it himself
            MV(ORI, ['through_on', 'left 4', 'down 5', 'right 2', 'turn_up']),                                                               # and comes and stands behind you
            HEAL,
        ]),
    ])]

    def finish_ending(card, flag, prelude, kind):
        """the choice, the card, and then home: the epilogue is on another map, and starts itself there"""
        return prelude + BLACK + ending(card, flag) + [
            PLATES('off'), S('pfm_set(:rb_finale_clear)'), SETV(1), S('pfm_set(:rb_epilogue, :%s)' % kind), {'transfer': {'map': 100, 'x': 34, 'y': 54, 'dir': 'down'}}]

    # Three endings, and in each of them you do something about it before anybody speaks (SCRIPTBOOK D.2). With nobody behind you (1D)
    # Harlan and Orin say less, and with the stands cleared (1E) Harlan has something to add.
    # 1A: a hand on the Cradle, and the Crucible's lock goes. Then you step back with nothing in either of them
    open_sky = finish_ending('PF_RB_ENDING_OPEN_SKY', 'rb_ending_open_sky', [
        MV('player', ['through_on', 'up', 'through_off']), {'wait': 10}, SE('Anim/HealBell'), {'wait': 12},
        MV('player', ['through_on', 'dir_fix_on', 'down', 'down', 'dir_fix_off', 'through_off']), {'wait': 10},
        P('ORIN', 'shocked', "You're stepping back from it? With all seventeen hovering right in front of you?!"),
        TURN(ORI, 'up'), {'wait': 8},
        P('ORIN', 'sad', "...Not a lock. Not a charter. You're really giving them straight back to the wind and tide."),
        {'tone': [20, 16, 0, 0, 40]}, IF('Prismfall::EarnedEnding.many_hands?', [PLATES('seven')], [PLATES('up')]), {'tone': [60, 55, 40, 0, 30]}, {'wait': 24},
        UP_TO(HAR, 11, 13), {'waitmove': True}, {'wait': 8},
        IF(EMPTY, [
            P('HARLAN', 'sad', "You broke every lock in Velmora on your own spine, kid. Hope the quiet feels worth it."),
        ], [
            SE('Cries/SWELLOW'), MV(SWE[0], [{'opacity': 255}, {'speed': 4}, 'right 5', 'up', 'right 6', 'down', 'right 6', 'turn_left', 'left 8', 'up', 'left 10', {'opacity': 0}], wait=False),
            MV(SWE[1], ['wait 6', {'opacity': 255}, {'speed': 4}, 'left 6', 'down', 'left 5', 'up', 'left 6', 'turn_right', 'right 9', 'down', 'right 9', {'opacity': 0}], wait=False), {'wait': 30},
            P('HARLAN', 'happy', "Look at those Swellow, right down over the ring. First time in twelve years they didn't bolt."),
            IF(ALONE, [N('Champion Harlan', "Empty stands, zero bruises, and seventeen Plates flying free. Never seen its like.")]),
        ]),
        {'wait': 20}], 'open_sky')
    # 1C: the switch, and it all winds down slowly, onto the pylons. Then it's somebody's job to watch it
    vigil = finish_ending('PF_RB_ENDING_QUIET_VIGIL', 'rb_ending_quiet_vigil', [
        MV('player', ['through_on', 'up', 'through_off']), {'wait': 8}, SE('Switch'), {'wait': 6}, SE('Anim/metal'), {'wait': 12},
        PLATES('back'),
        P('ORIN', 'sad', "You refused my seat, beat my math... and still chose to wind the gauges down slowly."),
        P('ORIN', 'neutral', "I misjudged you. Maybe one generation's steady hand beats a permanent cage after all."),
        MV('player', ['through_on', 'dir_fix_on', 'down', 'dir_fix_off', 'through_off']), S('e = pfm_event("%s"); e.moveto(13, 17) if e' % ZYG),
        UP_TO(HAR, 11, 12), MV(ZYG, ['through_on', {'opacity': 255}, {'speed': 3}, 'up 5', 'turn_up']), {'waitmove': True}, {'wait': 10},
        TURN(HAR, 'right'), MV('player', ['turn_left']),
        IF(EMPTY, [
            P('HARLAN', 'neutral', "No town marched up these stairs with you. Guess you and I know how a quiet watch feels."),
        ], [
            P('HARLAN', 'happy', "Heavy coat to share, Champion. Glad I don't have to watch the horizon alone anymore."),
            IF(ALONE, [N('Champion Harlan', "Took them both solo so nobody in those rows bled. You're already twice the steward I was.")]),
        ]),
        TURN(HAR, 'up', wait=False), MV('player', ['turn_up']), {'wait': 24}], 'quiet_vigil')
    # 1B: one pylon in the ring has never had anything on it. You put an empty Ball there, and go back and stand with the rest of them
    hearths = finish_ending('PF_RB_ENDING_SEVEN_HEARTHS', 'rb_ending_seven_hearths', [
        MV(ORI, ['through_on', 'wait 10', 'left 2', 'up 3', 'turn_left'], wait=False), *WALK(6, 8, 'left', first='x'), {'wait': 8},
        SE('GUI storage put down'), MV(BALL, [{'script': 'self.y_offset = -14'}, {'opacity': 255}, {'jump': [0, 0]}]), {'wait': 14}, SE('Cries/ARCEUS'), {'wait': 10},
        P('ORIN', 'shocked', "One empty Ball, on the eighteenth pylon... That's your answer to a starving winter?!"),
        *WALK(12, 12, 'up'), TURN(ORI, 'right', wait=False),
        PLATES('seven'), {'tone': [40, 20, 0, 0, 30]}, {'wait': 24},
        IF(EMPTY, [
            P('ORIN', 'sad', "You handed every town its Plate back, even after none of them marched for you. Stubborn fool."),
        ], [
            UP_TO(HAR, 11, 13), {'waitmove': True}, {'wait': 8},
            P('HARLAN', 'happy', "Seven arcs heading home. Not one tower hoarding heat—seven towns keeping each other alive."),
            P('ORIN', 'neutral', "...Winter will still bite. Let's see if seven ordinary hearths really outlast my furnace."),
            IF(ALONE, [P('HARLAN', 'happy', "And you cleared both doors before a single stone cracked. That's what a hearth looks like.")]),
        ]),
        {'wait': 20}], 'seven_hearths')
    # Before it starts, somebody counts them (SCRIPTBOOK D.1; the last line of it is Reuben's and Gemini's, word for word: REVIEW 71.2). It's
    # whoever is still beside you, or Harlan if you sent them up. They come back in every time; they only say it once.
    seventeen = "Seventeen Plates. The eighteenth type never needed one: Normal is Arceus's own."
    counted = lambda who, name, expr, first: [P(who, expr, first), N(name, seventeen)]
    count = [
        IF(ALONE, [UP_TO(HAR, 11, 14)], [UP_TO(PAR, 13, 14, look=AS_PARTNER)]), {'waitmove': True}, {'wait': 6},
        IF('!pfm?(:rb_ch20_seventeen)', [
            S('pfm_set(:rb_ch20_seventeen)'),
            IF(ALONE, counted('HARLAN', 'Champion Harlan', 'serious', "Stands are clear—your partner got every soul out both doors. Now look up, \\PN."), [
                MV(PAR, ['turn_left', 'wait 8', 'turn_right', 'wait 8', 'turn_up']),
                IF(BESIDE % 'REID', counted('REID', 'Reid', 'shocked', "Look round the ring! Seventeen of them lit up, and the last one's blank!"), [
                    IF(BESIDE % 'ROMAN', counted('ROMAN', 'Roman', 'serious', "Count the pylons, \\PN. Seventeen lit, and one that's been bare this whole time."), [
                        IF(BESIDE % 'TESSA', counted('TESSA', 'Tessa', 'shocked', "It's Mural Three. Seventeen in a ring, and one blank. It's been the floor plan all along."),
                           counted('MILA', 'Mila', 'shocked', "Whoa, my whole scarf's standing on end! Seventeen of them blazing, and one blank!"))])])]),
            P('ORIN', 'serious', "Then answer all eighteen, \\PN. Show me what Velmora looks like without my cage."),
        ])]
    arceus = [IF('pfm?(:rb_ch20_orin_done)', [
        *MARK, IF('!Prismfall::SeventeenPlates.on?', [PLATES('there'), PLATES('let_go')]), PUT(ORI, 10, 14, 'up'),
        {'tone': [-34, -28, 10, 20, 40]}, {'wait': 30}, SE('Cries/ARCEUS'), SHAKE(2, 4, 50),
        S('Prismfall::StageTableau.show("pf_stage_ch20_prism_finale", 4.0)'), S('Prismfall::StageTableau.hide'),
        *count,
        IF('Prismfall::Eighteen.battle', [
            {'tone': [0, 0, 0, 0, 20]}, PLATES('alone'), SE('Cries/ARCEUS'), {'wait': 20},
            # nobody asks: it's who you've been since Saltmere
            IF('Prismfall::EarnedEnding.kind == :open_sky', open_sky, [
                IF('Prismfall::EarnedEnding.kind == :quiet_vigil', vigil, hearths)]),
        ], [PLATES('off')]),
    ])]
    return tag + offer + orin + arceus


# ---- Ruin ------------------------------------------------------------------------------------------------------------
def ruin():
    from story_reboot_ch13 import TURN
    # they don't leave when they've lost: they get up, and go and stand behind whoever's left
    back = lambda who, *legs: MV(who, ['through_on', {'speed': 3}, *legs])
    return [
        IF('!pfm?(:rb_ch20_ruin_f1)', [
            *[PUT(w, x, 9) for w, x in ((R_TES, 10), (R_MIL, 11), (R_ORI, 12), (R_REI, 13), (R_ROM, 14))],
            *WALK(12, 13, 'up', first='x'), {'wait': 20},
            P('ORIN', 'serious', "Funny how history rhymes, \\PN. All five of us spent a year at each other's throats..."),
            MV(R_ORI, ['turn_left', 'wait 5', 'turn_right', 'wait 5', 'turn_down']),
            P('ORIN', 'angry', "...until you showed us what a real tyrant looks like."),
            MV(R_REI, ['down']),
            P('REID', 'sad', "I tore myself to hell chasing you. Still rather lose with them than win like you."),
            MV(R_TES, ['down']),
            P('TESSA', 'angry', "You aren't touching the Jewel! Not while one of us can still throw a Poké Ball!"),
            MV(R_MIL, ['down']),
            P('MILA', 'serious', "We started this circuit together—and we're ending it together if that's what it takes!"),
            MV(R_ROM, ['down']),
            P('ROMAN', 'angry', "Shut up and battle, \\PN! Let's finish this!"),
            MV(R_TES, ['down', 'turn_down'], wait=False), MV(R_MIL, ['down', 'turn_down']),
            IF(ARENA + 'TrainerBattle.start(:RIVAL_TESSA, "Tessa", 4, :RIVAL_MILA, "Mila", 4)', [
                S('pfm_set(:rb_ch20_ruin_f1)'),
                MV(R_MIL, ['dir_fix_on', 'up', 'dir_fix_off'], wait=False), MV(R_TES, ['dir_fix_on', 'up', 'dir_fix_off', 'turn_right']),
                P('TESSA', 'sad', "...Don't let them past you, Reid..."),
                back(R_TES, 'left', 'up 3', 'right 2', 'turn_down'), back(R_MIL, 'up 3', 'turn_down'),
                HEAL,
            ]),
        ]),
        IF('pfm?(:rb_ch20_ruin_f1) && !pfm?(:rb_ch20_ruin_f2)', [
            *[PUT(w, x, y) for w, x, y in ((R_TES, 11, 7), (R_MIL, 10, 7), (R_ORI, 12, 9), (R_REI, 13, 10), (R_ROM, 14, 10))],
            *WALK(12, 13, 'up', first='x'),
            MV(R_ROM, ['through_on', 'left 2', 'down', 'turn_down']), {'wait': 10},                                  # in front of the two of them, and in your way
            P('ROMAN', 'angry', "Told you back in Lumen to bring six real Pokémon. Never thought I'd wish you hadn't."),
            MV(R_REI, ['down', 'turn_down']),
            P('REID', 'angry', "One last push, Roman—shoulder to shoulder! For Ferrow's Landing!"),
            IF(ARENA + 'TrainerBattle.start(:RIVAL_REID, "Reid", 6, :RIVAL_ROMAN, "Roman", 6)', [
                S('pfm_set(:rb_ch20_ruin_f2)'),
                MV(R_ROM, ['dir_fix_on', 'left', 'dir_fix_off', 'turn_right']), MV(R_REI, ['turn_right', 'wait 8']),
                P('REID', 'sad', "...Mina... I'm sorry..."),
                back(R_ROM, 'left 2', 'up 4', 'right 4', 'turn_down'), back(R_REI, 'right', 'up 4', 'turn_down'),
                HEAL,
            ]),
        ]),
        IF('pfm?(:rb_ch20_ruin_f2) && !pfm?(:rb_ch20_ruin_f3)', [
            *[PUT(w, x, 7) for w, x in ((R_MIL, 10), (R_TES, 11), (R_ROM, 13), (R_REI, 14))], PUT(R_ORI, 12, 9),
            *WALK(12, 13, 'up', first='x'), MV(R_ORI, [{'speed': 3}, 'down 2', 'turn_down']), {'wait': 10},
            P('ORIN', 'serious', "Every road they walked, every dream they carried—and you emptied them all to fill a belt."),
            P('ORIN', 'angry', "If there is one ounce of mercy left in Velmora, it stops you right here!"),
            IF(ARENA + 'TrainerBattle.start(:DIRECTOR_ORIN, "Orin", 2)', [
                S('pfm_set(:rb_ch20_ruin_f3)'),
                P('ORIN', 'sad', "...You won. Look around the stands, Champion. Not a single cheer."),
                MV('player', ['turn_left', 'wait 14', 'turn_right', 'wait 14', 'turn_up']),                          # you do
                MV(R_ORI, ['through_on', {'speed': 3}, 'right', 'turn_left']),                                            # and he gets out of the way
                HEAL,
            ]),
        ]),
        IF('pfm?(:rb_ch20_ruin_f3)', [
            *[PUT(w, x, 7) for w, x in ((R_MIL, 10), (R_TES, 11), (R_ROM, 13), (R_REI, 14))], PUT(R_ORI, 13, 11, 'left'),
            *WALK(12, 12, 'up', first='x'), {'tone': [-60, -70, -30, 60, 40]}, {'wait': 24},
            PLATES('there'), {'wait': 20}, PLATES('slam'), FLASH(255, 255, 255, 235, 18), SHAKE(8, 12, 50),
            MV(R_MIL, [{'opacity': 0}], wait=False), MV(R_TES, [{'opacity': 0}], wait=False), MV(R_ROM, [{'opacity': 0}], wait=False), MV(R_REI, [{'opacity': 0}], wait=False), MV(R_ORI, [{'opacity': 0}]),
            SE('Cries/ARCEUS'), S('Prismfall::StageTableau.show("pf_stage_ch20_prism_finale", 3.0)'), S('Prismfall::StageTableau.hide'),
            IF('Prismfall::Eighteen.battle', [
                {'tone': [-20, -20, -20, 120, 20]}, PLATES('stone'), S('pbBGMFade(3.0); pbBGSFade(3.0)'), {'wait': 60},
            ] + BLACK + [
                S('pfm_card(:PF_RB_ENDING_RUIN, "RUIN ENDING — THE HOLLOW JEWEL")'),
                PLATES('off'), S('pfm_set(:ruin_ending_clear)'), SETV(1), S('pfm_set(:rb_epilogue, :ruin)'), {'transfer': {'map': 100, 'x': 34, 'y': 54, 'dir': 'down'}},
            ], [PLATES('off')]),
        ]),
    ]


def on_top(event):
    """drawn over whoever and whatever is on the floor"""
    return dict(event, pages=[dict(p, on_top=True) if p.get('graphic') else p for p in event['pages']])


def altar_finale():
    scene = [IF('$game_variables[169] == 0', [IF(RUIN, ruin(), canon())])]
    is_ruin, not_ruin = 'choice(:ch12_ruin_ponr) == :ruin', 'choice(:ch12_ruin_ponr) != :ruin'
    here = lambda who, at, sprite, cond, **kw: extra(who[3:], at, sprite, 'down', CH20, AT(1), cond=cond, **kw)
    return [
        ev('RB Crucible finale (Altar Stage)', (11, 13), page([]),
           page(scene, cond=CH20, trigger='autorun', through=True),
           page(HIDE, cond=AT(1))),
        here(ORI, (12, 6), 'ORIN', not_ruin), here(SOL, (12, 8), 'SOLIS', not_ruin), here(ILA, (13, 7), 'ILANA', not_ruin), here(PAR, (9, 16), 'REID', not_ruin),
        here(HAR, (11, 17), 'HARLAN', not_ruin), here(ZYG, (13, 17), 'Followers/ZYGARDE', not_ruin, step=True),
        *[on_top(here(n, at, 'Followers/SWELLOW', not_ruin, step=True)) for n, at in zip(SWE, ((3, 9), (21, 8)))], on_top(here(BALL, (5, 8), 'Object ball', not_ruin)),
        here(R_ORI, (12, 9), 'ORIN', is_ruin), here(R_REI, (13, 9), 'REID', is_ruin), here(R_TES, (10, 9), 'TESSA', is_ruin), here(R_MIL, (11, 9), 'MILA', is_ruin), here(R_ROM, (14, 9), 'ROMAN', is_ruin),
    ]


# ---- 100: Ferrow's Landing, afterwards. Tessa's porch, and the end of the pier, where you're left standing. -------------------------
E_TES, E_BALL, E_BRO = 'RB Tessa (epilogue porch)', 'RB Ball (epilogue porch)', 'RB Net-mender'
FIVE = {'REID': ('RB Reid (epilogue)', (33, 53), 'right'), 'ROMAN': ('RB Roman (epilogue)', (35, 53), 'left'), 'JUNO': ('RB Juno (epilogue)', (33, 56), 'down'),
        'TESSA': ('RB Tessa (epilogue)', (35, 55), 'left'), 'MILA': ('RB Mila (epilogue)', (33, 55), 'down')}
POD = ['RB Lapras %d (epilogue)' % i for i in (1, 2, 3)]


def epilogue():
    who = {k: v[0] for k, v in FIVE.items()}
    EP = 'pfm_get(:rb_epilogue)'
    # SCRIPTBOOK D.3: every ending has its own conversation. It's the spring after (Mila's snow, Gran's letter), and nobody is owed a rematch
    door = [P('TESSA', 'neutral', "You trusted us with the stands and held that floor solo. Don't turn into a statue on me.")]             # PF-77 section 5, 1E
    alone = [                                                              # 1D: two of them came, and they aren't here to cheer
        TURN(who['ROMAN'], 'face_player'),
        P('ROMAN', 'deadpan', "No victory parade, no town flags. You broke the Crucible on raw math and six Pokémon."),
        TURN(who['TESSA'], 'face_player'),
        P('TESSA', 'neutral', "Nobody marched up from Mirefen, Verdance, or Frostwick. Still—the tides are moving again."),
        {'wait': 14},
        P('TESSA', 'sad', "You won. Just try not to spend the rest of your life walking out of every room alone.")]
    alone_vigil = [                                                         # 1D inside 1C: nobody came, and you wound it down by hand and took the watch (PF-78, 3.1)
        TURN(who['ROMAN'], 'face_player'),
        P('ROMAN', 'deadpan', "No flags, no parade. You wound the Crucible down by hand and took Harlan's desk."),
        P('ROMAN', 'neutral', "Not one town marched up those stairs for you. You still signed on to audit their valves."),
        TURN(who['TESSA'], 'face_player'),
        P('TESSA', 'neutral', "Mirefen, Verdance, Frostwick: none of them sent a boat. Yet you took the watch anyway."),
        {'wait': 14},
        P('TESSA', 'sad', "You kept the gauges steady, \\PN. Don't sit behind that desk till you turn into Orin."),
        TURN(who['ROMAN'], 'face_player'),
        P('ROMAN', 'smug', "Send the quarterly sheets if Magnus touches a breaker. Someone should check your math.")]
    lines = {
        'open_sky': [
            P('JUNO', 'happy', "Look past the breakwater—three Lapras riding the spring swell without a single beacon buoy."),
            TURN(who['MILA'], 'right'),
            P('MILA', 'happy', "Gran wrote from Frostwick. Pine smoke out every chimney, and wild Snom back on the eaves."),
            TURN(who['TESSA'], 'face_player'),
            IF(ALONE, door, [P('TESSA', 'happy', "Don't get misty on my pier. Next boat out, I'm taking Saltmere's circuit from scratch.")]),
            MV(who['REID'], ['face_player', {'jump': [0, 0]}]),
            P('REID', 'happy', "Mina's already arguing with Larch over her starter. Told her to beat my Ferrow record first."),
            TURN(who['ROMAN'], 'left'),
            P('ROMAN', 'deadpan', "Chaos in seven kingdoms, zero central oversight—and somehow the tide charts look cleaner."),
            TURN(who['ROMAN'], 'face_player'),
            P('ROMAN', 'smug', "Keep your roster sharp. Wild Plates mean tougher brackets, and I don't drop two in a row.")],
        'seven_hearths': [
            MV(who['MILA'], ['face_player', {'jump': [0, 0]}]),
            P('MILA', 'happy', "Frostwick's drifts buried half the lane in February—and Saltmere's dockers dug us out by noon!"),
            TURN(who['JUNO'], 'face_player'),
            P('JUNO', 'happy', "Perrin baked forty loaves for the sleds! Turns out seven towns don't need a gilded roof."),
            TURN(who['TESSA'], 'face_player'),
            IF(ALONE, door, [P('TESSA', 'smug', "Took every stubborn baker, miner, and courier in Velmora—and one rookie who wouldn't fold.")]),
            MV(who['REID'], ['face_player', {'jump': [0, 0]}]),
            P('REID', 'happy', "Mina hung your Festival ticket over our stove! Says we're throwing supper for the whole dock."),
            TURN(who['ROMAN'], 'left'),
            P('ROMAN', 'deadpan', "Seven towns trading coal without a single Crownhaven invoice. My accountants would faint."),
            MV(who['MILA'], ['turn_right', {'jump': [0, 0]}]),
            P('MILA', 'happy', "Shut up and grab a bowl, city boy! Gran's stew beats spreadsheets every single time!")],
        'quiet_vigil': [
            TURN(who['ROMAN'], 'face_player'),
            P('ROMAN', 'serious', "You took Harlan's ledger instead of walking off. Half the Council already hates your audits."),
            P('ROMAN', 'smug', "Good. Means you're cutting the right valves. Call me if Magnus tries rewiring a breaker."),
            TURN(who['JUNO'], 'face_player'),
            P('JUNO', 'sad', "I'm sending root-readings from Verdance every fortnight. Don't drown yourself in ink up there."),
            TURN(who['MILA'], 'face_player'),
            P('MILA', 'neutral', "Sled-run's open anytime you need cold air, Champion. Gran saved your bunk by the stove."),
            TURN(who['TESSA'], 'face_player'),
            IF(ALONE, door, [P('TESSA', 'serious', "Ferry boards in ten. You took the watch so we stayed free—just don't turn into Orin.")]),
            MV(who['REID'], ['face_player', {'jump': [0, 0]}]),
            P('REID', 'happy', "Hey, if you ever get stiff behind a desk, I'll kick the door in and drag you down to the docks.")],
    }
    swim = [MV(p, ['through_on', {'speed': 3}, 'right %d' % n], wait=False) for p, n in zip(POD, (12, 12, 10))]
    light = {'open_sky': [12, 6, -6, 0], 'quiet_vigil': [40, 6, -34, 0], 'seven_hearths': [34, 0, -20, 0]}
    good = [
        # the porch: your eyes are there, and you aren't
        S('$game_player.transparent = true; $game_player.moveto(12, 33)'),
        S('[["%s", 12, 32, 4], ["%s", 13, 31, 2]].each { |n, x, y, d| e = pfm_event(n); (e.moveto(x, y); e.direction = d; e.opacity = 255) if e }' % (E_TES, E_BRO)),
        *[IF('%s == :%s' % (EP, k), [{'tone': v + [24]}]) for k, v in light.items()], S('PrismfallStaging.black = false'), {'wait': 30},
        MV(E_BRO, ['through_on', 'down', 'turn_down']), {'wait': 12},
        # nobody ever came when you called (v8's 1D): he gets as far as the case, and leaves it latched
        IF('Prismfall::EarnedEnding.empty_ring?', [
            {'wait': 40}, MV(E_TES, ['turn_right', 'wait 10']), {'wait': 20}, MV(E_BRO, ['turn_left', 'wait 20', 'turn_up']), {'wait': 16}, TURN(E_TES, 'left'), {'wait': 26}], [
            SOFT('Battle catch click', 80), {'wait': 8},                                                                         # the case on the rail: one click
            MV(E_BALL, [{'opacity': 255}, {'jump': [0, 0]}]), SOFT('Battle ball drop', 60), {'wait': 14},
            MV(E_TES, ['turn_right', 'wait 10']), {'wait': 8}, TURN(E_BRO, 'left'), {'wait': 10}, TURN(E_TES, 'left'), {'wait': 26}]),               # she looks, and then she's got something in her eye
        *BLACK,
        # and the pier
        S('$game_player.moveto(34, 54); $game_player.direction = 2; $game_player.transparent = false'),
        *[IF(EMPTY, [S('e = pfm_event("%s"); e.opacity = 255 if e' % who[k]) for k in ('ROMAN', 'TESSA')], [S('e = pfm_event("%s"); e.opacity = 255 if e' % v) for v in who.values()])], *[S('e = pfm_event("%s"); e.opacity = 255 if e' % p) for p in POD],
        *[IF('%s == :%s' % (EP, k), [{'tone': v + [24]}]) for k, v in light.items()], S('PrismfallStaging.black = false'), {'wait': 16},
        *swim, {'wait': 40}, SE('Cries/LAPRAS'), {'wait': 40},
        IF(EMPTY, [IF('%s == :quiet_vigil' % EP, alone_vigil, alone)], [IF('%s == :%s' % (EP, k), v) for k, v in lines.items()]),
        {'wait': 20}, TURN(who['ROMAN'], 'down', wait=False), TURN(who['REID'], 'down', wait=False), TURN(who['MILA'], 'down', wait=False), TURN(who['TESSA'], 'down', wait=False), MV('player', ['turn_down']),
        SE('Cries/LAPRAS'), {'wait': 70}, *BLACK, *ROADS, S('pfm_set(:rb_epilogue, nil); $game_map.need_refresh = true'), {'wait': 10}, *FADEIN, S('PrismfallStaging.black = false')]
    # Ruin: the pier you came in on. A gull goes, a door shuts, and somebody behind it is talking to Mina. That's all anybody says. (Dr. Solis's
    # three lines for this pier wait for step 4: nobody has seen her on this route since Lake Rime, until she walks with you from Ch15.)
    empty = [
        S('$game_map.events.each_value { |e| e.opacity = 0 if !e.character_name.to_s.empty? }; pbBGMStop; pbBGSStop'),
        {'tone': [-30, -34, -10, 170, 40]}, S('PrismfallStaging.black = false'), {'wait': 50},
        SE('Cries/WINGULL'), {'wait': 24}, MV('player', ['turn_left', 'wait 24', 'turn_right', 'wait 24', 'turn_up', 'wait 20']), SE('Door close'), {'wait': 22},
        N('Behind the Door', "...Come back inside, Mina. Don't look out the window. Just stay behind the table."),
        {'wait': 30}, MV('player', [{'speed': 2}, 'up 3', 'wait 30', 'turn_down', 'wait 40']),
        *BLACK, *ROADS, S('pfm_set(:rb_epilogue, nil); $game_map.need_refresh = true'), {'transfer': {'map': 491, 'x': 12, 'y': 9, 'dir': 'down'}}, *FADEIN, S('PrismfallStaging.black = false')]
    good_only = 'map_flag(:rb_epilogue)'
    there = {'var': [STEP, 1]}
    look = lambda name, at, sprite, d, **kw: ev(name, at, page([]), page([{'comment': 'Condition: ' + good_only}], sprite, d, cond=there, through=True, opacity=0, **kw))
    return [ev('RB Epilogue', (30, 58), page([]), page([{'comment': 'Condition: ' + good_only}, IF('%s == :ruin' % EP, empty, good)], cond=there, trigger='autorun', through=True)),
            look(E_TES, (12, 32), 'TESSA', 'left'), look(E_BALL, (13, 33), 'Object ball', 'down')] + \
           [look(n, at, k, d) for k, (n, at, d) in FIVE.items()] + \
           [look(p, at, 'Followers/LAPRAS', 'right', step=True) for p, at in zip(POD, ((18, 54), (16, 56), (20, 57)))]


def main():
    SL.patch('491_temple_arena_altar_stage.yaml', 491, altar_finale(), tag=TAG)
    SL.patch('100_ferrows_landing.yaml', 100, epilogue(), tag=TAG)
    print('story_reboot_ch20: 491, 100 patched cleanly')


if __name__ == '__main__':
    main()
