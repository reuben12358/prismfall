"""Story reboot, Chapter 14 "The Quiet Vigil": story/63_REBOOT_SCRIPT_CH14.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb). No narration boxes (Claude, 2026-12-23): the script's bracketed lines happen on the map, or somebody
says them. The helpers for that are Chapter 13's.

Steps (V163 RB_CH14_STEP, Cap 78, Ysolde Gym 14):
  0 Lantern Hospice (384): Ysolde's hospice (Canon). Ruin: the hospice door on Gravenmoor (380) is barred
    and Ysolde turns you away on the step                                                             -> 1
  1 Gravenmoor Gym 14 (394, Ysolde): badge hook in 053_StoryReboot.rb                                 -> 2
  2 Giratina's Reverse Depths (806): StageTableau "pf_stage_ch14_giratina" -> Canon: the rift's question
    (flavour only) / Ruin: Giratina by force -> Giratina boss (:GIRATINA_DEPTHS) -> Ruin: RIVAL_JUNO 7   -> 3 (V102 = 15)

Side content:
  - Travelling Octave #6 (Glaceon Specialist, Gravenmoor 380) -> Gift Eevee + every banked stone
    (Prismfall::Reboot.octave_payoff!).

    python3 -I layouts/story_reboot_ch14.py && python3 -I build.py 380 384 806 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHAKE, FLASH, SHOW, GONE, BUBBLE, TURN, WALK, FADE, BACK_IN, extra      # the stage business

TAG = 'reboot_ch14'
STEP = 'RB_CH14_STEP'
NAMES.update({'YSOLDE': 'Ysolde', 'JUNO': 'Juno', 'TESSA': 'Tessa', 'CORVIN': 'Corvin'})
RUIN = 'Prismfall::Tallies.ruin?'
NOT_RUIN = 'choice(:ch12_ruin_ponr) != :ruin'
ONLY_CANON = [{'comment': 'Condition: ' + NOT_RUIN}]


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH14_STEP >= n
CH14 = {'var': ['STORY_CHAPTER', 14]}


# ---- 384: Lantern Hospice: Ysolde's ward (Scene 14.1, Canon) ----------------------------------------------------------
# Ghost and Ice Pokemon lie on the benches; the Snorunt by the east window shivers until Ysolde has seen to it. A Lampent
# keeps the rounds. Tessa stands dripping by the door. Juno has come in ahead of you with the peat, and Corvin is up from Mirefen with his
# crates, and has something in his coat pocket that a Shuppet can smell. Then Ysolde tells the four of you what nobody was to know: who has been
# holding the seam shut, and what Crownhaven means to do if it opens. (PF-78, SCRIPTBOOK section 1; the words are Gemini's.)
YS, TE, SNORUNT, SHUPPET = 'RB Ysolde (Hospice)', 'RB Tessa (Hospice)', 'RB Snorunt (Hospice)', 'RB Shuppet (Hospice)'
JU_H, CO_H = 'RB Juno (Hospice)', 'RB Corvin (Hospice)'
SPLIT = 'pfm?(:rb_tessa_split)'


def hospice():
    tessa_warm = [
        SE('Anim/Water2'), MV(TE, [{'jump': [0, 0]}]), {'wait': 6}, TURN('player', 'left'),
        MV(TE, ['turn_right', 'right', 'up', 'right']),
        P('TESSA', 'neutral', "Glad you made it through the fog, \\PN. Half Downflame's markers vanished overnight."),
        P('TESSA', 'deadpan', "I tracked Orin's flags to the Barrow arch. His teams refuse to cross the steps."),
        N('Tessa', "Whatever sleeps under Gravenmoor scares the Directorate. Means we're in the right town."),
        TURN(JU_H, 'left'),
        P('JUNO', 'happy', "Tessa! Your boots are leaking peat across Ysolde's rug. Sit by the hearth two minutes!"),
        P('TESSA', 'smug', "My boots are fine, Juno. Keep your moss jars away from my notebook."),
    ]
    tessa_cool = [
        SE('Anim/Water2'), MV(TE, [{'jump': [0, 0]}]), {'wait': 6}, TURN('player', 'left'), {'wait': 16},
        TURN(TE, 'right'),
        P('TESSA', 'deadpan', "Don't look surprised, \\PN. We don't have to walk together to hunt the same ghosts."),
        N('Tessa', "Directorate scouts bolted off the Barrow steps an hour ago. Something rattled them bad."),
        TURN(JU_H, 'left'),
        P('JUNO', 'sad', "Tessa, please, you're shivering. At least take a cup of ginger broth before you go."),
        P('TESSA', 'neutral', "I'm fine, Juno. Earn Ysolde's badge, \\PN. Don't expect me watching your back."),
    ]
    heist = [                                                               # in past the candles, a hand in his pocket, and home again
        TURN('player', 'up'), TURN(JU_H, 'up'), MV(CO_H, ['turn_down']),
        P('CORVIN', 'deadpan', "I brought three crates of carbolic salve from Mirefen, and nobody mentioned the damp."),
        MV(SHUPPET, ['through_on', {'speed': 4}, 'right 5', 'down 2', 'turn_right']),
        SE('Cries/SHUPPET'), SE('GUI storage pick up'), MV(SHUPPET, [{'jump': [0, 0]}]),
        BUBBLE(CO_H, 3), TURN(CO_H, 'left'),
        MV(SHUPPET, ['through_on', {'speed': 5}, 'left 5', 'up 2', 'turn_down', {'speed': 3}], wait=False),
        P('CORVIN', 'surprised', "Oi! My ginger biscuits! That Shuppet just picked my coat pocket clean!"),
        TURN(YS, 'left'),
        P('YSOLDE', 'happy', "Forgive her, Doctor Mott. She smells clove and brown sugar from three cots away."),
        TURN(CO_H, 'right'),
        P('CORVIN', 'deadpan', "Honestly? Better manners than Crownhaven's auditors. At least ghosts eat what they steal."),
        P('JUNO', 'happy', "Hah! Should've wrapped them in waxed cloth, Corvin. Nothing in a clinic survives ginger."),
        TURN(CO_H, 'down'),
        IF(SPLIT, [P('TESSA', 'deadpan', "...Hmph. Keep your pockets buttoned, doc.")],
           [P('TESSA', 'happy', "First honest laugh since Cragholm. Don't worry, doc, I'll buy you a fresh tin.")]),
        {'wait': 14},
    ]
    truths = [
        MV(YS, ['face_player']), TURN('player', 'right'), {'wait': 8},
        P('YSOLDE', 'sad', "You saw my cots fill whenever Orin pulls a Plate, \\PN. Hear the rest of it."),
        N('Ysolde', "Twelve years ago, when the Bleed began fraying Antumbra, Harlan came through Gate A alone."),
        # "ever since", in the script. In two stories out of three Zygarde has been in pieces since the throne
        P('YSOLDE', 'deadpan', "Until Lucent, his Zygarde fed its cells into the seam, holding the seam shut by will."),
        TURN(CO_H, 'right'),
        P('CORVIN', 'shocked', "Wait. Zygarde isn't just patrolling borders? It's been acting as Antumbra's stitchwork?"),
        P('YSOLDE', 'sad', "Quietly, without a single thank-you from the Council. And there is a worse clause on file."),
        N('Ysolde', "If Antumbra's cracks ever reach Elowen, Crownhaven keeps an old standing order."),
        P('YSOLDE', 'angry', "Their engineers are instructed to blast the Gates shut from outside and bury this kingdom."),       # "wardens", in the script: three of those are in this room
        BUBBLE(JU_H, 3),
        P('JUNO', 'shocked', "Blast the Gates?! With Gravenmoor and Lucent full of families, and Mrs. Mara right outside!"),
        P('CORVIN', 'deadpan', "Tidy Crownhaven triage. Cut off the limb so the capital never feels the chill."),
        P('TESSA', 'angry', "Damn them. Not a line in the charter, and they've had strike teams slated to seal the Gates."),
        IF(SPLIT, [
            N('Tessa', "I'm logging every word of that. Stay out of my way at the Barrow."),
            MV(TE, ['through_on', 'down', 'right 2', 'down', {'opacity': 0}]),
        ], [
            N('Tessa', "I'm logging every word of that. Win Ysolde's badge. I'll watch the Barrow lane."),
            MV(TE, ['through_on', {'speed': 4}, 'down 3', {'opacity': 0}]),
        ]),
        SE('Door exit'), {'wait': 10}, TURN('player', 'up'), TURN(CO_H, 'down'),
        P('CORVIN', 'neutral', "I'll finish shelving Ysolde's tonics before catching the Gate B coach home. Mind yourself."),         # "barge": Gate B is in a desert
        TURN(YS, 'face_player', wait=False), TURN('player', 'right'),
        P('YSOLDE', 'happy', "The living hurry so loudly through fog. Meet me in the Hollow Cathedral when ready."),
        N('Ysolde', "Let the quiet test whether you bring anger, \\PN, or care."),
    ]
    scene = [IF('$game_variables[163] == 0', [
        MV('player', ['up 2']), {'wait': 14},
        SE('Bell'), {'wait': 12}, MV(SNORUNT, ['step_anime_off']), {'wait': 16}, SE('Cries/SNORUNT'), {'wait': 10},
        MV(YS, ['turn_down', 'wait 4', 'down 3', 'face_player']),
        P('YSOLDE', 'neutral', "Step softly, \\PN. Leave the iron clamor of Cragholm on the threshold."),
        IF('pfm?(:rb_anom_2)', [N('Ysolde', "The kettle is on. I did say it would be.")]),                       # you met her by the water in Ebbmouth (story_zzz_sightings.py)
        N('Ysolde', "Every tremor from Lake Rime and Darkglass rings through Antumbra like a cracked bell."),
        P('YSOLDE', 'sad', "Crownhaven speaks of the seventeen Plates like weapons, or fuel, or crowns."),
        TURN(YS, 'up'),
        N('Ysolde', "Here, we sit in the dark beside the creatures who feel each seam tear open."),
        {'wait': 6}, TURN(YS, 'left'),
        P('YSOLDE', 'neutral', "Another traveller came in from the moor mist earlier: muddy boots, ink-stained sleeves."),
        IF(SPLIT, tessa_cool, tessa_warm),
    ] + heist + truths + [SETV(1)])]
    later = [P('YSOLDE', 'neutral', "The Hollow Cathedral sits north of the square, \\PN. Listen to the bells first.")]
    # the two who stay to help say one thing again if you ask them
    stays = lambda name, at, sprite, d, said: ev(name, at, page([]), page(ONLY_CANON, sprite, d, cond=CH14), page(ONLY_CANON + said, sprite, d, cond=AT(1)), page(HIDE, cond=AT(2)))
    return [
        ev(YS, (14, 8),
           page([]),
           page(scene, 'YSOLDE', 'up', cond=CH14, trigger='autorun'),
           page(later, 'YSOLDE', 'down', cond=AT(1)),
           page(HIDE, cond=AT(2))),
        extra(TE[3:], (9, 13), 'TESSA', 'left', CH14, AT(1), hidden=False, through=False),
        stays(JU_H, (13, 13), 'JUNO', 'up', [P('JUNO', 'neutral', "I rode up from Verdance with clean moss-salve and peat jars for Ysolde's patients.")]),
        stays(CO_H, (11, 9), 'CORVIN', 'up', [P('CORVIN', 'neutral', "I'll finish shelving Ysolde's tonics before catching the Gate B coach home. Mind yourself.")]),
        patient(SNORUNT, (14, 7), 'SNORUNT', 'down', trembling=True),
        patient(SHUPPET, (5, 7), 'SHUPPET', 'down'),
        patient('RB Cubchoo (Hospice)', (5, 10), 'CUBCHOO', 'right'),
        patient('RB Phantump (Hospice)', (8, 6), 'PHANTUMP', 'up'),
        ev('RB Lampent (Hospice)', (9, 11), page([]),
           {'commands': [], 'trigger': 'action', 'move': 'custom', 'speed': 1, 'freq': 3, 'through': True, 'step_anime': True, 'cond': CH14,
            'graphic': {'sprite': 'Followers/LAMPENT', 'dir': 'left'},
            'route': ['left 2', 'wait 40', 'up 2', 'wait 30', 'right 2', 'wait 40', 'down 2', 'wait 30']},
           page(HIDE, cond=AT(3))),
    ]


def patient(name, at, species, d, trembling=False):
    cry = [SE('Cries/' + species), MV('self', ['turn_down'])]
    return ev(name, at, page([]), page(cry, 'Followers/' + species, d, cond=CH14, step=trembling),
              page(cry, 'Followers/' + species, d, cond=AT(1)), page(HIDE, cond=AT(3)))


# ---- 380: Gravenmoor: Juno at the gate, Aunt Mara by the hospice, the bells (Canon), the barred hospice door (Ruin), Travelling Octave #6 --------
# (PF-78, SCRIPTBOOK section 1; the words are Gemini's. The places are mine: the town was drawn again after they were written, mapgen/natural/drawn/
# gravenmoor_380.py.) Three places nobody can walk round, story_zzz_sightings.py --squares 380 checks them after a redraw:
#     the foot of the gate stair (40 to 43, 61)      the only way into town from Downflame
#     the hospice forecourt (64 to 66, 40, and 69, 38 to 39)      its two ways in, the stair up from the lane and the drying ground
#     the foot of the cathedral stair (42 to 45, 23)      the only way down from Ysolde's gym
YS_STEP = 'RB Ysolde (Hospice step)'
SEXTON, JU_ARR = 'RB Gate Sexton (Arrival)', 'RB Juno (Arrival)'
MARA, BUNDLE, JU_MARA = 'RB Aunt Mara (Forecourt)', 'RB Bundle (Forecourt)', 'RB Juno (Forecourt)'
PRIEST, JU_STEP, TE_STEP = 'RB Lantern-Priest (Steps)', 'RB Juno (Steps)', 'RB Tessa (Steps)'


def once(flag, cmds): return [IF('!%s && !pfm?(:%s)' % (RUIN, flag), [S('pfm_set(:%s)' % flag)] + cmds + [S('$game_map.need_refresh = true')])]


def gravenmoor():
    wipe = N('Gate Sexton', "Wipe the red dust off your heels, mainlander. Gravenmoor keeps quiet cobbles.")
    arrival = once('rb_ch14_arrival_done', [
        *WALK(41, 61, 'up', first='x'), {'wait': 6}, TURN('player', 'right'), wipe,
        SE('Anim/Knock'), MV(JU_ARR, [{'opacity': 255}, {'speed': 5}, 'down 4', {'jump': [0, 0]}, {'speed': 3}], wait=False), TURN('player', 'up'), {'waitmove': True},
        P('JUNO', 'happy', "\\PN! Thank goodness. I thought Downflame's fog swallowed your trail!"),
        N('Gate Sexton', "Your friend with the flower's been pacing my gatehouse since noon. Take her inside."),
        P('JUNO', 'neutral', "I rode up from Verdance with clean moss-salve and peat jars for Ysolde's patients."),
        N('Juno', "Ever since Lake Rime and Cragholm shook, her hospice cots have stayed full."),
        TURN(JU_ARR, 'left'), {'wait': 10}, TURN(JU_ARR, 'down'),
        P('JUNO', 'sad', "Notice how quiet the eaves are here? Not one Pidove on the gutters."),
        N('Juno', "Just wet slate and braziers burning upside down. It gets under your skin."),
        P('JUNO', 'surprised', "Oh, Tessa beat us both in by an hour. Mud up to her shins, scowling at every fence."),
        N('Juno', "She marched straight for Lantern Hospice on the east terrace. Wouldn't touch hot tea."),
        P('JUNO', 'happy', "Walk over with me? Corvin even brought medicine crates up through Gate B from Mirefen."),
        N('Juno', "First let me help Mrs. Mara up the east lane. Her slate roof is leaking again."),
        P('JUNO', 'neutral', "East terrace past the graves, \\PN. Follow the copper lamps to the Hospice."),
        MV(JU_ARR, ['through_on', {'speed': 4}, 'up 5', {'opacity': 0}]),
    ])
    mara = once('rb_ch14_mara_done', [
        *WALK(66, 39, 'up'), TURN(MARA, 'down', wait=False), TURN(JU_MARA, 'right'),
        N('Aunt Mara', "Mind the puddle, dear. The fog drips straight through Antumbra's mortar now."),
        P('JUNO', 'happy', "Grab that wool bundle before the mist soaks it, Mrs. Mara! Here, I've got the twine."),
        SE('GUI storage put down'), MV(BUNDLE, [{'jump': [0, 0]}]), {'wait': 6}, TURN(MARA, 'left'),
        N('Aunt Mara', "Bless your quick hands. Half the slate on my north gable slid off Tuesday night."),
        N('Aunt Mara', "Coal's triple what it cost last autumn, and dry birch might as well be gold leaf."),
        P('JUNO', 'surprised', "Wait. These coal vouchers have a Mirefen harbour stamp on the corner!"),
        N('Aunt Mara', "My stubborn niece sends them up from the mainland whenever the frost turns mean."),
        IF('pfm?(:rb_ilana_ch6_seen)', [N('Aunt Mara', "A Gale Post runner dropped this wool off yesterday. No return name on the tag, as usual.")]),
        N('Aunt Mara', "Works for big folks in Crownhaven now. Thinks I can't tell her handwriting on the slip."),
        P('JUNO', 'sad', "She doesn't come home for winter?"),
        N('Aunt Mara', "Says the mainland needs fixing first so our roofs stay standing. Proud fool of a girl."),
        {'wait': 10}, TURN(MARA, 'down'),
        N('Aunt Mara', "Go on to Ysolde's ward, you two. My kettle's cracked, and hers still pours straight."),
        TURN(JU_MARA, 'down'),
        P('JUNO', 'neutral', "See you inside the Hospice, \\PN!"),
        MV(JU_MARA, ['through_on', {'speed': 4}, 'left', 'up']), SE('Door enter'), MV(JU_MARA, [{'opacity': 0}]),
    ])
    mara_after = [N('Aunt Mara', "Dry wool and two clean coal slips. Tell my niece her roof's patched if you ever meet her.")]
    # you come down the steps to them; or you flew over the steps, and walked up to the priest
    bells = lambda came_down: once('rb_ch14_bellsteps_done', (WALK(43, 23, 'down', first='x') if came_down else []) + [
        SE('Bell'), {'wait': 12}, SE('Bell'), {'wait': 14}, *[TURN(n, 'up' if came_down else 'face_player', wait=False) for n in (PRIEST, JU_STEP, TE_STEP)],
        N('Synod Lantern-Priest', "Hear that double chime, challenger? The Barrow doors east of town just unlatched."),
        TURN(JU_STEP, 'left'), *([TURN('player', 'left')] if came_down else []), {'wait': 6},
        P('JUNO', 'surprised', "Look at the brazier beside the steps. Its flame is hanging straight down off the brass rim!"),
        *([TURN('player', 'down')] if came_down else []),
        N('Synod Lantern-Priest', "Old Antumbra's glass is thin tonight. Our Synod keeps the bells so mainlanders remember why."),
        N('Synod Lantern-Priest', "When the Plates fell three centuries back, Giratina folded this realm behind the mirror."),
        N('Synod Lantern-Priest', "Antumbra took the shock so Velmora wouldn't split. Our seam is the hinge between both sides."),
        TURN(TE_STEP, 'left'), TURN(PRIEST, 'right', wait=False),
        P('TESSA', 'shocked', "Wait. Giratina? The dragon in the old Barrow rubbings actually lives beneath Noonless?"),
        N('Synod Lantern-Priest', "Beneath the Barrow Sanctum, where gravity turns over and the Spooky Plate rests untouched."),
        N('Synod Lantern-Priest', "Directorate crews marched down twice with brass drills. Both teams bolted at the stair."),
        TURN(JU_STEP, 'up'),
        P('JUNO', 'sad', "Because Giratina doesn't guard a vault for Crownhaven. It guards the mirror hinge itself."),
        TURN(TE_STEP, 'up'),
        IF(SPLIT, [
            P('TESSA', 'deadpan', "Don't look at me like we're a squad, \\PN. I'm logging what spooked Orin's scouts."),
            N('Tessa', "You've got Badge Fourteen. Go see what's down that Barrow before his drills try again."),
        ], [
            P('TESSA', 'smug', "Fourteen badges, and you didn't even let Ysolde's Chandelure roast your coat."),
            N('Tessa', "I checked the east arch while you fought. Orin's survey stakes stop ten yards short."),
        ]),
        P('TESSA', 'neutral', "At least one relic down here doesn't need a brass padlock to keep Orin's clerks out."),
        P('JUNO', 'neutral', "Ysolde said she'll meet us down at the Reverse Depths landing once the mist settles."),
        N('Juno', "East through the Noonless Gate, \\PN, into the Barrow Sanctum. Come back in one piece!"),
        TURN(PRIEST, 'up'),
        N('Synod Lantern-Priest', "Walk steady across the inverted stone. Giratina listens to footsteps, not titles."),
        MV(TE_STEP, ['through_on', {'speed': 4}, 'right 6', {'opacity': 0}], wait=False), MV(JU_STEP, ['through_on', {'speed': 4}, 'right 8', {'opacity': 0}]),
    ])

    def trigger(base, tiles, start, until, scene):
        out = strips(base, tiles, start, scene)
        for e in out: e['pages'].append(page([], cond=until, through=True))
        return out
    barred = [IF(RUIN, [
        IF('$game_variables[163] == 0', [
            SE('Door close'), {'wait': 8}, SE('Switch'), {'tone': [-62, -64, -36, 60, 16]},      # the lamps go down, one house deep
            MV('Hospice Duskull', ['face_player', 'wait 6', 'backward'], wait=False), {'wait': 24},
            MV(YS_STEP, ['down']), SHOW(YS_STEP), {'wait': 8},                                   # out of the dark behind it
            P('YSOLDE', 'angry', "Every paper lantern dimmed the moment your boots hit my flagstones, \\PN."),
            N('Ysolde', "My patients curl under their cots when stolen Plates rattle on your belt."),
            P('YSOLDE', 'sad', "They don't fear anger, child. They recoil from someone who weighs living things like fuel."),
            P('YSOLDE', 'deadpan', "Twelve years Harlan's Zygarde fed cells into the seam so this town wouldn't split."),
            N('Ysolde', "Tear Antumbra's seam open, and Crownhaven's standing order is to blast the Gates shut."),
            P('YSOLDE', 'deadpan', "This roof shelters the bruised, not the hand that bruises them. My door stays barred."),
            P('YSOLDE', 'angry', "Want Badge Fourteen? Come to the Hollow Cathedral. Take your match and leave our dead."),
            GONE(YS_STEP), SE('Door close'), {'wait': 6}, SE('Switch'), {'tone': [0, 0, 0, 0, 30]},
            SETV(1),
        ], [SE('Anim/Knock'), {'wait': 20},
            N('Lantern-Sister', "We're not open to you. Please don't knock. They can hear it's you.")]),
        BACK,
    ])]
    octave = [IF('pfm?(:rb_octave6_done)',
                 [N('Octave Singer (Frost)', "Six voices sung in harmony, and six stones paid in full!"),
                  N('Octave Singer (Frost)', "Raise that Eevee boldly, \\PN—the final two Octaves wait in Underveil and the Gloamwood.")],
                 [N('Octave Singer (Frost)', "Meadow, marsh, cinder, tide, gale... five chords carried across Velmora to this frosty stone."),
                  N('Octave Singer (Frost)', "Snow on a graveyard sings the clearest note of all. Can your team keep time with my Glaceon?"),
                  CH(['Accept the Frost test.', 'Not yet.'],
                     [[IF('Prismfall::Reboot.wild_pair([[:GLACEON, 77, 0]], :SNOWY_MOUNTAIN)',
                          [SE('Item get'),
                           N('Octave Singer (Frost)', "Magnificent! A flawless frost-tempo—even the moor-fog hushed to hear that cadence!"),
                           N('Octave Singer (Frost)', "The Travelling Octave's sixth voice keeps its oldest promise. Hold out your hands, \\PN—"),
                           N('Octave Singer (Frost)', "This Eevee has waited across six kingdoms for a trainer who truly listens!"),
                           S('Prismfall::Reboot.octave_payoff!'),
                           N('Octave Singer (Frost)', "And every single Evolution Stone our singers banked along your journey pours into your pack at once!"),
                           N('Octave Singer (Frost)', "Give it a stone, walk it under moonlight, or let it choose its own sky. You earned every note!"),
                           S('pfm_set(:rb_octave6_done)')],
                          [N('Octave Singer (Frost)', "The frost outlasted your rhythm. Warm your hands by a lantern and try again.")])],
                      [N('Octave Singer (Frost)', "No rush. The snow holds its note until you're ready.")]], cancel=1)])]
    return [
        ev('RB Hospice door (barred)', (65, 37),
           page([], through=True),
           page(barred, cond=CH14, trigger='touch', through=True)),
        extra(YS_STEP[3:], (65, 35), 'YSOLDE', 'down', CH14, AT(1)),
        ev('RB Octave #6 (Frost)', (31, 34), page([]), page(octave, 'trainer_OCTAVE_SINGER', 'down', cond=CH14)),
        # the flame hangs straight down off the rim, and so it does for whoever you are (tools/art/brazier_upside_down.py)
        *[ev('RB Brazier %s (Steps)' % w, at, page([]), page([], 'pf_brazier_down', 'down', cond=CH14, step=True)) for w, at in (('W', (41, 23)), ('E', (46, 23)))],
    ] + trigger('RB Gravenmoor gate', [(x, 61) for x in (40, 41, 42, 43)], CH14, AT(1), arrival) + [
        extra(SEXTON[3:], (44, 62), 'trainer_EMBALMER', 'left', CH14, AT(1), cond=NOT_RUIN, hidden=False, through=False, cmds=[wipe]),
        extra(JU_ARR[3:], (41, 56), 'JUNO', 'down', CH14, AT(1), cond=NOT_RUIN),
    ] + trigger('RB Hospice forecourt', [(64, 40), (65, 40), (66, 40), (69, 38), (69, 39)], CH14, AT(1), mara) + [
        ev(MARA, (67, 38), page([]), page(ONLY_CANON + mara_after, 'NPC 11', 'down', cond=CH14), page(HIDE, cond=AT(3))),
        extra(BUNDLE[3:], (68, 38), 'pf_road_crate', 'down', CH14, AT(3), cond=NOT_RUIN, hidden=False, through=False),
        extra(JU_MARA[3:], (66, 38), 'JUNO', 'right', CH14, AT(1), cond=NOT_RUIN + ' && !map_flag(:rb_ch14_mara_done)', hidden=False, through=False),
    ] + trigger('RB Cathedral steps', [(x, 23) for x in (42, 43, 44, 45)], AT(2), AT(3), bells(True)) + [
        extra(PRIEST[3:], (43, 25), 'trainer_LANTERN_ACOLYTE', 'up', AT(2), AT(3), cond=NOT_RUIN, hidden=False, through=False,        # he'll tell somebody who flew over the steps, too
              cmds=[IF('pfm?(:rb_ch14_bellsteps_done)', [TURN(PRIEST, 'face_player'), N('Synod Lantern-Priest', "Walk steady across the inverted stone. Giratina listens to footsteps, not titles.")], bells(False))]),
        *[extra(n[3:], at, who, 'up', AT(2), AT(3), cond=NOT_RUIN + ' && !map_flag(:rb_ch14_bellsteps_done)', hidden=False, through=False)
          for n, at, who in ((JU_STEP, (42, 25), 'JUNO'), (TE_STEP, (44, 25), 'TESSA'))],
    ]


# ---- 806: Giratina's Reverse Depths: the Mirror Trial (Scene 14.2) ----------------------------------------------------
# You climb the stair and somebody comes down from the altar to meet you, step for step: your reflection. The Spooky Plate
# hangs over the altar at (27,8), Giratina comes out of the rift at (27,10). On the Ruin Route your reflection shakes its
# head at you, and you go through it.
SPOOKY, GIR, MIRROR = 'RB Spooky Plate (Depths)', 'RB Giratina (Depths)', 'RB Reflection (Depths)'
RIPPLES = ['RB Rift ripple %d (Depths)' % i for i in (1, 2, 3, 4)]
STONES = ['RB Drifting stone %d (Depths)' % i for i in (1, 2, 3, 4)]
JUNO, TSAR = 'RB Juno (Depths)', 'RB Tsareena (Depths)'


def reverse_depths():
    done = [SETV(3), {'var': ['STORY_CHAPTER', 15]}]
    still = {'tone': [-104, -110, -34, 80, 50]}
    # the sound goes, the stones leave the floor, and the two of you walk up to each other
    tilt = [still] + [MV(n, [{'speed': 1}, 'dir_fix_on', {'opacity': 90}, 'up', {'opacity': 255}, 'up'], wait=False) for n in STONES] + [
        S('pbScrollMapTo(27, 12, 3)'), {'wait': 24}, MV(MIRROR, [{'opacity': 70}, 'wait 3', {'opacity': 150}, 'wait 3', {'opacity': 230}]),
    ] + WALK(27, 17, 'up') + [MV(MIRROR, ['down 3'], wait=False), MV('player', ['up 3']), {'waitmove': True}, {'wait': 12}]
    parts = [SHOW(r, wait=False, slow=3) for r in RIPPLES] + [SE('Anim/Water3'), {'waitmove': True}, {'wait': 10}]
    closes = [MV(r, ['turn_up'], wait=False) for r in RIPPLES] + [{'waitmove': True}] + [GONE(r, wait=False, slow=3) for r in RIPPLES] + [{'waitmove': True}]
    canon = tilt + [
        TURN(MIRROR, 'left', wait=False), TURN('player', 'left'), {'wait': 12}, TURN(MIRROR, 'right', wait=False), TURN('player', 'right'), {'wait': 12},
        TURN('player', 'up'), {'wait': 20}, TURN(MIRROR, 'down'), {'wait': 14},   # it is a moment late
    ] + parts + [
        SE('Cries/GIRATINA'),
        S('Prismfall::StageTableau.show("pf_stage_ch14_giratina", 2.6)'),
        MV(GIR, [{'opacity': 255}]),
        S('Prismfall::StageTableau.hide'), {'wait': 14},
        N('Echo of the Rift', "No Directorate drums follow here. Only the mirror between what broke and what lasts."),
        MV(MIRROR, ['down']), {'wait': 6},
        N('Echo of the Rift', "Fourteen badges: do you come to mend Velmora, or only to break the man caging it?"),
        CH(["For Velmora, even if the miracles fade gently.", "For every friend and town caught between the Plates."],
           [[S('pfm_set(:rb_ch14_rift_velmora)'),
             MV(MIRROR, [{'opacity': 170}, 'wait 8', {'opacity': 110}]),
             N('Echo of the Rift', "Then walk without fear of a quieter age. Even cooling embers warm steady hands.")],
            [S('pfm_set(:rb_ch14_rift_friends)'),
             MV(MIRROR, ['turn_left', 'wait 8', 'turn_right', 'wait 8', 'turn_down']),
             N('Echo of the Rift', "Then remember every name you swore to shelter. A mirror keeps what crowns forget.")]], cancel=0),
        MV(MIRROR, [{'opacity': 50}, 'wait 4', {'opacity': 0}]), {'wait': 10},
        {'tone': [-150, -154, -88, 120, 40]}, MV(GIR, [{'speed': 1}, 'down']), SHAKE(1, 3, 50), {'wait': 10},
        MV('player', ['backward']), {'wait': 24},                                 # nothing makes a sound. It leans on you
        IF('Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)', [
            {'wait': 10}] + [MV(n, [{'speed': 2}, 'dir_fix_on', 'down 2', 'dir_fix_off'], wait=False) for n in STONES] + [
            {'tone': [0, 0, 0, 0, 60]}, {'waitmove': True}, SE('Anim/rock1'), {'wait': 24},
            MV(GIR, [{'speed': 1}, 'down', 'wait 16', 'dir_fix_on', 'up', 'dir_fix_off']), {'wait': 16},      # one bow
            MV(GIR, ['turn_up', {'speed': 2}, 'up 2']), {'wait': 8},
            SE('Anim/Darkness2'), {'tone': [-70, -74, -20, 60, 24]}, {'wait': 16},
            GONE(SPOOKY, wait=False, slow=6), GONE(GIR, slow=6), SE('Anim/Water3'),
        ] + closes + [
            {'tone': [0, 0, 0, 0, 40]}, {'wait': 30},
            N('Echo of the Rift', "The Spooky Plate stays below, folded in cold glass where brass drills cannot reach."),
            N('Echo of the Rift', "Let Orin bring his drums to the arch. The mirror will not answer."),
        ] + [GONE(n, wait=False) for n in STONES] + [{'waitmove': True}, S('pbScrollMapToPlayer(4)')] + done),
    ]
    juno = [
        S('pbScrollMapTo(27, 12, 4)'),
    ] + WALK(27, 9, 'up') + [
        S('pbScrollMapTo(27, 12, 4)'), {'wait': 10}, SE('Anim/Ice5'), SHAKE(2, 9, 10), {'wait': 10}, SE('GUI storage pick up'), GONE(SPOOKY), FLASH(170, 90, 230, 150, 12),
        {'tone': [-74, -80, -22, 50, 24]}, {'wait': 30},                          # and the light it gave goes with it
        SE('Anim/Knock'), {'wait': 6}, SE('Anim/Knock'), {'wait': 5}, SE('Anim/Knock'), BUBBLE('player'), {'wait': 6}, TURN('player', 'down'),
        MV(JUNO, [{'opacity': 255}, {'speed': 5}, 'up 7']), {'wait': 8},          # running, all the way up the stair
        P('JUNO', 'angry', "STOP! \\PN! I rode from Verdance praying every rumor was a lie!"),
        P('JUNO', 'sad', "They said you shattered Lucent's throne. I swore they were wrong. I swore I knew you!"),
        MV(JUNO, [{'speed': 3}, 'up']),
        N('Juno', "Remember Gossamer Wood?! Laughing about who'd reach Crownhaven's gate first?!"),
        {'wait': 14}, MV(JUNO, ['up']),
        P('JUNO', 'angry', "Look at your hands, \\PN! Drop the Spooky Plate, or go straight through ME!"),
        IF('setBattleRule("field", :HOLLOW_CATHEDRAL); TrainerBattle.start(:RIVAL_JUNO, "Juno", 7)', [
            SHOW(TSAR), SE('Cries/TSAREENA'), {'wait': 10}, MV(JUNO, [{'graphic': ['kneel_JUNO', 0, 6, 0]}]), {'wait': 20},
            P('JUNO', 'crying', "...I couldn't stop you. Even with everything I learned since Ferrow's Landing..."),
            MV(JUNO, [{'graphic': ['kneel_JUNO', 0, 8, 0]}]),
            P('JUNO', 'sad', "Go on, then. Take the Spooky Plate. Take all of them... Just don't look back at me."),
            MV(JUNO, [{'graphic': ['kneel_JUNO', 0, 6, 0]}]),
            MV('player', ['through_on', 'left', 'down 8', 'through_off'], wait=False), {'wait': 30},              # past the two of them, and you don't
            {'tone': [-255, -255, -255, 0, 30]}, {'waitmove': True}, {'wait': 30}, S('pbScrollMapToPlayer(0)'),
        ] + done + BACK_IN),
    ]
    ruin = [
        IF('!pfm?(:rb_ch14_ruin_giratina)', tilt + [
            MV(MIRROR, ['turn_left', 'wait 4', 'turn_right', 'wait 4', 'turn_left', 'wait 4', 'turn_down']), {'wait': 16},
            SE('Anim/Ice8'), FLASH(200, 150, 255, 200, 14), SHAKE(6, 12, 16), MV(MIRROR, [{'opacity': 0}], wait=False),
            MV('player', [{'speed': 5}, 'up 1', {'speed': 3}]), {'wait': 10},
        ] + parts + [
            S('Prismfall::StageTableau.show("pf_stage_ch14_giratina", 2.6)'),
            MV(GIR, [{'opacity': 255}]),
            S('Prismfall::StageTableau.hide'), {'wait': 6},
            SHAKE(8, 14, 24), MV(GIR, [{'jump': [0, 1]}]), {'wait': 8},           # its mouth is open, and there is no sound
            IF('Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)', [
                S('pfm_set(:rb_ch14_ruin_giratina)'),
                {'wait': 10}, SHAKE(3, 8, 30), MV(GIR, ['dir_fix_on', {'speed': 2}, 'up', 'dir_fix_off']), GONE(GIR, slow=5)] + closes
                + [GONE(n, wait=False) for n in STONES] + [{'tone': [0, 0, 0, 0, 40]}, {'wait': 20}]),
        ]),
        IF('pfm?(:rb_ch14_ruin_giratina)', juno),
    ]
    scene = [IF('$game_variables[163] == 2', [IF(RUIN, ruin, canon)])]
    # row 24 as it was, and the stair itself, which is the only way up: the floor under it is eleven tiles wide
    t = strips('RB Mirror trial', [(x, 24) for x in (25, 26, 27, 28)] + [(x, 21) for x in (25, 26, 27, 28, 29)], AT(2), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(3), through=True))
    on, off = AT(2), AT(3)
    # and at the bottom of the stair, which is as wide as the way down is, the two of them are waiting (14.3; PF-78, Gemini's words)
    YS_EX, JU_EX, gone = 'RB Ysolde (Depths exit)', 'RB Juno (Depths exit)', {'var': ['STORY_CHAPTER', 16]}
    debrief = once('rb_ch14_depths_debrief', [
        *WALK(28, 40, 'down', first='x'), TURN(YS_EX, 'up', wait=False), TURN(JU_EX, 'right'),
        P('JUNO', 'shocked', "\\PN! You're freezing. Did Giratina actually let you walk back down that stair?!"),
        TURN(YS_EX, 'left'),
        P('YSOLDE', 'happy', "Listen to the cavern rim, Miss Hale. The glass stopped ringing a minute ago."),
        TURN(YS_EX, 'up'),
        N('Ysolde', "Giratina didn't hoard the Spooky Plate, and it didn't strike in spite."),
        P('YSOLDE', 'neutral', "It judged your nerve, bowed once, and folded the Plate deep beyond Orin's cranes."),
        P('JUNO', 'sad', "Third proof, \\PN. Saltmere's tide, Wormwood's moss, and now Giratina bowing once."),
        N('Juno', "None of them want Orin's furnace. They just need people stubborn enough not to flinch."),
        P('JUNO', 'happy', "I'm riding ahead to alert Verdance and Maren about Crownhaven's Gate order."),
        N('Juno', "Next stop's east off Noonless, across Slag Mesa to Cogsworth and Magnus's foundry!"),
        P('YSOLDE', 'neutral', "Mind the ash across Slag Mesa, \\PN. Antumbra remembers who walked its glass cleanly."),
        N('Ysolde', "When the bells ring for Crownhaven, Gravenmoor will not forget what you spared."),
        MV(JU_EX, ['through_on', {'speed': 4}, 'down 6', {'opacity': 0}], wait=False), MV(YS_EX, ['through_on', {'speed': 3}, 'down 6', {'opacity': 0}]), {'waitmove': True}, SE('Door exit'),
    ])
    for e in (down := strips('RB Depths stair foot', [(x, 38) for x in (25, 26, 27, 28, 29)], AT(3), debrief)):
        e['pages'].append(page([], cond=gone, through=True))
    waits = NOT_RUIN + ' && !map_flag(:rb_ch14_depths_debrief)'
    return t + down + [
        extra(YS_EX[3:], (28, 41), 'YSOLDE', 'up', AT(3), gone, cond=waits, hidden=False, through=False),
        extra(JU_EX[3:], (27, 40), 'JUNO', 'right', AT(3), gone, cond=waits, hidden=False, through=False),
        extra(SPOOKY[3:], (27, 8), 'pf_mirror_plate', 'up', on, off, hidden=False, step=True),
        extra(GIR[3:], (27, 10), 'Followers/GIRATINA_1', 'down', on, off, step=True),
        extra(MIRROR[3:], (27, 9), 'pf_reflection_pc', 'down', on, off),
    ] + [extra(r[3:], at, 'pf_hush_ripple', 'down', on, off, step=True) for r, at in zip(RIPPLES, ((26, 9), (28, 9), (25, 11), (29, 11)))
    ] + [extra(n[3:], at, 'pf_cave_rock_L', 'down', on, off) for n, at in zip(STONES, ((24, 12), (30, 13), (24, 17), (30, 17)))] + [
        extra(JUNO[3:], (27, 20), 'JUNO', 'up', on, off),
        extra(TSAR[3:], (28, 11), 'Followers/TSAREENA', 'left', on, off),
    ]


def main():
    SL.patch('384_lantern_hospice.yaml', 384, hospice(), tag=TAG)
    SL.patch('380_gravenmoor.yaml', 380, gravenmoor(), tag=TAG)
    SL.patch('806_giratinas_reverse_depths.yaml', 806, reverse_depths(), tag=TAG)
    print('story_reboot_ch14: 384, 380, 806 patched cleanly')


if __name__ == '__main__':
    main()
