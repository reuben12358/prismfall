"""Story reboot, Chapter 14 "The Quiet Vigil": story/63_REBOOT_SCRIPT_CH14.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb). No narration boxes (Claude, 2026-12-23): the script's bracketed lines happen on the map, or somebody
says them. The helpers for that are Chapter 13's.

Steps (V163 RB_CH14_STEP, Cap 78, Ysolde Gym 14):
  0 Lantern Hospice (384): Ysolde's hospice (Canon), and the paper Corvin found in his crates: Crownhaven's standing order to blast
    the Gates. What do you do with it? (:ch14_gate_order: warn the square, wire it to Mila, or seal it; REVIEW 94.) People answer for it
    on 380, here, on 806 and in Chapter 17. Ruin: the hospice door on Gravenmoor (380) is barred and Ysolde turns you away on the step -> 1
  1 Gravenmoor Gym 14 (394, Ysolde): badge hook in 053_StoryReboot.rb                                 -> 2
  2 Giratina's Reverse Depths (806): StageTableau "pf_stage_ch14_giratina" -> Canon: the rift speaks (it asked a question until
    2026-12-31; nothing weighed the answer, so the question went: REVIEW 94) / Ruin: Giratina by force -> Giratina boss
    (:GIRATINA_DEPTHS) -> Ruin: RIVAL_JUNO 7                                                          -> 3 (V102 = 15)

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
# crates, and has something in his coat pocket that a Shuppet can smell. Then Ysolde shows you what is in the dish by her lamp, Corvin shows you what
# was clipped inside his manifest, and it's yours to say what's done with it. (PF-78, SCRIPTBOOK section 1 as rewritten in REVIEW 94; the words are Gemini's.)
GATE = 'ch14_gate_order'
WARNED = 'pf_chose?(:%s, :warn_gravenmoor)' % GATE
YS, TE, SNORUNT, SHUPPET = 'RB Ysolde (Hospice)', 'RB Tessa (Hospice)', 'RB Snorunt (Hospice)', 'RB Shuppet (Hospice)'
JU_H, CO_H = 'RB Juno (Hospice)', 'RB Corvin (Hospice)'
SPLIT = 'pfm?(:rb_tessa_split)'


def hospice():
    tessa_warm = [
        SE('Anim/Water2'), MV(TE, [{'jump': [0, 0]}]), {'wait': 6}, TURN('player', 'left'),
        MV(TE, ['turn_right', 'right', 'up', 'right']),
        P('TESSA', 'neutral', "Glad you made it through the fog, \\PN. Orin's scouts bolted off the Barrow arch."),
        TURN(JU_H, 'left'),
        P('JUNO', 'happy', "Tessa! Your boots are leaking peat across Ysolde's rug. Sit by the hearth two minutes!"),
        P('TESSA', 'smug', "My boots are fine, Juno. Keep your moss jars away from my notebook."),
    ]
    tessa_cool = [
        SE('Anim/Water2'), MV(TE, [{'jump': [0, 0]}]), {'wait': 6}, TURN('player', 'left'), {'wait': 16},
        TURN(TE, 'right'),
        P('TESSA', 'deadpan', "Don't look surprised, \\PN. We don't have to walk together to hunt the same ghosts."),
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
    # What you do with the paper. Each answer is somebody's to carry out, and somebody's to mind.
    warn = [
        S('pf_choose(:%s, :warn_gravenmoor)' % GATE),
        P('JUNO', 'angry', "I'm telling Mrs. Mara right now before the fog thickens! Come back safe, \\PN!"),
        MV(JU_H, ['through_on', {'speed': 4}, 'down 2', {'opacity': 0}]), SE('Door exit'), {'wait': 8}, TURN(CO_H, 'down'),
        P('CORVIN', 'neutral', "Good call. Folks deserve to pack before Crownhaven drops the bolts."),
    ]
    wire = [
        S('pf_choose(:%s, :broadcast_mila)' % GATE), TURN(TE, 'right'),
        P('TESSA', 'angry', "Smart. Hand it here. I'll wire Mila's relay before Orin's clerks can burn the copies."),
        SE('GUI storage pick up'), {'wait': 8}, TURN(CO_H, 'down'),
        P('CORVIN', 'deadpan', "Crownhaven will lock Gate B the minute that airs. Still better than dying quiet."),
    ]
    seal = [
        S('pf_choose(:%s, :seal_quiet)' % GATE), TURN(YS, 'up'), {'wait': 6}, TURN(YS, 'face_player'),
        P('YSOLDE', 'sad', "A stampede on wet slate breaks necks before cracks do. I'll lock the sheet in my desk."),
        BUBBLE(JU_H, 3),
        P('JUNO', 'angry', "Mrs. Mara's fifty yards outside, \\PN! Since when do we hide fires from people inside?!"),
        TURN(TE, 'right'),
        P('TESSA', 'deadpan', "Cold math. Hope you're fast enough at the Barrow to earn it."),
    ]
    truths = [
        MV(YS, ['face_player']), TURN('player', 'right'), {'wait': 8},
        P('YSOLDE', 'sad', "See this green shard beside my lamp? Harlan's Zygarde fed cells into the seam twelve years."),
        N('Ysolde', "Every time Orin pulls a Plate, it dims, and another patient limps through my door."),
        TURN(CO_H, 'down'), SE('GUI storage pick up'), {'wait': 6}, TURN('player', 'up'),
        P('CORVIN', 'deadpan', "Worse. This stamped sheet was clipped inside my Mirefen Gate B manifest by mistake."),
        P('CORVIN', 'angry', "Crownhaven's standing order: if cracks reach Elowen, blast the Gates shut from outside."),
        BUBBLE(JU_H, 3), TURN('player', 'down'),
        P('JUNO', 'shocked', "Bury Gravenmoor?! Mrs. Mara is fifty yards outside! \\PN, what do we do?!"),
        # "Mila's Gale Post", in the script: the Gale Post is Odessa's, and Mila is somebody it can reach
        CH(["Warn Mrs. Mara and the square tonight.", "Wire it to Mila by Gale Post. Make them deny it.", "Seal the paper here. Panic kills faster."],
           [warn, wire, seal], cancel=0),
        IF(SPLIT, [
            N('Tessa', "I've got what I came for. Stay out of my way at the Barrow."),
            MV(TE, ['through_on', 'down', 'right 2', 'down', {'opacity': 0}]),
        ], [
            N('Tessa', "Win Ysolde's badge, \\PN. I'll watch the Barrow lane."),
            MV(TE, ['through_on', {'speed': 4}, 'down 3', {'opacity': 0}]),
        ]),
        SE('Door exit'), {'wait': 10}, TURN('player', 'up'), TURN(CO_H, 'down'),
        P('CORVIN', 'neutral', "I'll shelve these tonics before the Gate B coach leaves. Mind yourself."),         # "barge": Gate B is in a desert
        TURN(YS, 'face_player', wait=False), TURN('player', 'right'),
        P('YSOLDE', 'happy', "Meet me in the Hollow Cathedral when ready. Let the quiet test your nerve, \\PN."),
    ]
    scene = [IF('$game_variables[163] == 0', [
        MV('player', ['up 2']), {'wait': 14},
        SE('Bell'), {'wait': 12}, MV(SNORUNT, ['step_anime_off']), {'wait': 16}, SE('Cries/SNORUNT'), {'wait': 10},
        MV(YS, ['turn_down', 'wait 4', 'down 3', 'face_player']),
        P('YSOLDE', 'neutral', "Step softly, \\PN. Leave the iron clamor of Cragholm on the threshold."),
        IF('pfm?(:rb_anom_2)', [N('Ysolde', "The kettle is on. I did say it would be.")]),                       # you met her by the water in Ebbmouth (story_zzz_sightings.py)
        P('YSOLDE', 'sad', "Every tremor from Darkglass rings through Antumbra like a cracked bell."),
        {'wait': 6}, TURN(YS, 'left'),
        P('YSOLDE', 'neutral', "Another traveller came in earlier: muddy boots, ink-stained sleeves."),
        IF(SPLIT, tessa_cool, tessa_warm),
    ] + heist + truths + [SETV(1)])]
    later = [P('YSOLDE', 'neutral', "The Hollow Cathedral sits north of the square, \\PN. Listen to the bells first.")]
    # the two who stay to help say one thing again if you ask them
    def stays(name, at, sprite, d, said, only=None):
        after = [{'comment': 'Condition: ' + NOT_RUIN + (' && ' + only if only else '')}]
        return ev(name, at, page([]), page(ONLY_CANON, sprite, d, cond=CH14), page(after + said, sprite, d, cond=AT(1)), page(HIDE, cond=AT(2)))
    return [
        ev(YS, (14, 8),
           page([]),
           page(scene, 'YSOLDE', 'up', cond=CH14, trigger='autorun'),
           page(later, 'YSOLDE', 'down', cond=AT(1)),
           page(HIDE, cond=AT(2))),
        extra(TE[3:], (9, 13), 'TESSA', 'left', CH14, AT(1), hidden=False, through=False),
        # she's gone to tell Mrs. Mara, if that's what you said
        stays(JU_H, (13, 13), 'JUNO', 'up', [P('JUNO', 'neutral', "I brought clean moss-salve from Verdance for Ysolde's patients. Her cots stay full.")],
              only='choice(:%s) != :warn_gravenmoor' % GATE),
        stays(CO_H, (11, 9), 'CORVIN', 'up', [P('CORVIN', 'neutral', "I'll shelve these tonics before the Gate B coach leaves. Mind yourself.")]),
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
SALLOW_STRAY = 'RB Maschiff (Forecourt)'


def once(flag, cmds): return [IF('!%s && !pfm?(:%s)' % (RUIN, flag), [S('pfm_set(:%s)' % flag)] + cmds + [S('$game_map.need_refresh = true')])]


def gravenmoor():
    wipe = N('Gate Sexton', "Wipe the red dust off your heels, mainlander. Gravenmoor keeps quiet cobbles.")
    arrival = once('rb_ch14_arrival_done', [
        *WALK(41, 61, 'up', first='x'), {'wait': 6}, TURN('player', 'right'), wipe,
        SE('Anim/Knock'), MV(JU_ARR, [{'opacity': 255}, {'speed': 5}, 'down 4', {'jump': [0, 0]}, {'speed': 3}], wait=False), TURN('player', 'up'), {'waitmove': True},
        P('JUNO', 'happy', "\\PN! Thank goodness. I thought Downflame's fog swallowed your trail!"),
        N('Gate Sexton', "Your friend with the flower's been pacing my gatehouse since noon. Take her inside."),
        P('JUNO', 'neutral', "I brought clean moss-salve from Verdance for Ysolde's patients. Her cots stay full."),
        TURN(JU_ARR, 'left'), {'wait': 10}, TURN(JU_ARR, 'down'),
        P('JUNO', 'sad', "Notice the eaves? No Pidove on the gutters, just braziers burning upside down."),
        P('JUNO', 'surprised', "Tessa beat us in by an hour, mud to her shins. Marched straight for Lantern Hospice."),
        P('JUNO', 'happy', "Corvin brought medicine crates up through Gate B too. Walk with me past Mrs. Mara's lane?"),      # "sent": he's in the room when you get there
        MV(JU_ARR, ['through_on', {'speed': 4}, 'up 5', {'opacity': 0}]),
    ])
    mara = once('rb_ch14_mara_done', [
        *WALK(66, 39, 'up'), TURN(MARA, 'down', wait=False), TURN(JU_MARA, 'right'),
        N('Aunt Mara', "Mind the puddle, dear. The fog drips straight through Antumbra's mortar now."),
        P('JUNO', 'happy', "Grab that wool bundle before the mist soaks it, Mrs. Mara! Here, I've got the twine."),
        SE('GUI storage put down'), MV(BUNDLE, [{'jump': [0, 0]}]), {'wait': 6}, TURN(MARA, 'left'),
        N('Aunt Mara', "Bless your quick hands. Half my north gable slid off Tuesday, and coal's triple last year."),
        P('JUNO', 'surprised', "Wait. These coal vouchers have a Mirefen harbour stamp on the corner!"),
        N('Aunt Mara', "My stubborn niece sends them up from the mainland whenever frost turns mean."),
        # HELD: Juno's "didn't that fixer at Lake Sallow carry a silver clasp just like this stamp?" (if :rb_ilana_ch7_sallow). Juno wasn't at Lake Sallow, and
        # nobody there wore or mentioned a clasp. What that scene did say is that Ilana's Gardevoir "drags home every limping stray between here and the
        # glass", so the stray is here: the Maschiff with the burn, on the porch by the door (SALLOW_STRAY, below). It's a stand-in, for Gemini.
        IF('pfm?(:rb_ilana_ch6_seen)', [N('Aunt Mara', "A Gale Post runner dropped this wool off yesterday. No return name on the tag, as usual.")]),
        N('Aunt Mara', "Works for big folks in Crownhaven now. Says the mainland needs fixing so our roofs hold."),
        {'wait': 10}, TURN(MARA, 'down'),
        N('Aunt Mara', "Go on to Ysolde's ward, you two. My kettle's cracked, and hers still pours straight."),
        TURN(JU_MARA, 'down'),
        P('JUNO', 'neutral', "See you inside the Hospice, \\PN!"),
        MV(JU_MARA, ['through_on', {'speed': 4}, 'left', 'up']), SE('Door enter'), MV(JU_MARA, [{'opacity': 0}]),
    ])
    mara_after = [IF(WARNED, [N('Aunt Mara', "Juno told me about Crownhaven's order. My crates are packed. Moving cots to the Barrow.")],
                     [N('Aunt Mara', "Dry wool and two clean coal slips. Tell my niece her roof's patched if you meet her.")])]
    # after the gate he has something to say to anybody who asks, and something else if the square has been told ("past the square", in the script: it's graves)
    sexton_talk = [IF(WARNED, [N('Gate Sexton', "Word reached the gatehouse. We're stacking dry lantern oil by the Barrow arch tonight.")],
                      [N('Gate Sexton', "Lantern Hospice sits east past the graves. Keep your voice down near the cots.")])]
    # you come down the steps to them; or you flew over the steps, and walked up to the priest
    bells = lambda came_down: once('rb_ch14_bellsteps_done', (WALK(43, 23, 'down', first='x') if came_down else []) + [
        SE('Bell'), {'wait': 12}, SE('Bell'), {'wait': 14}, *[TURN(n, 'up' if came_down else 'face_player', wait=False) for n in (PRIEST, JU_STEP, TE_STEP)],
        N('Synod Lantern-Priest', "Hear that double chime, challenger? The Barrow doors east of town just unlatched."),
        TURN(JU_STEP, 'left'), *([TURN('player', 'left')] if came_down else []), {'wait': 6},
        P('JUNO', 'surprised', "Look at the brazier beside the steps. Its flame is hanging straight down off the rim!"),
        *([TURN('player', 'down')] if came_down else []),
        N('Synod Lantern-Priest', "Giratina folded Antumbra behind that flame. Orin's brass drills bolted on the third stair."),
        TURN(TE_STEP, 'left'), TURN(PRIEST, 'right', wait=False),
        P('TESSA', 'neutral', "At least one relic down here doesn't need a brass padlock to keep Crownhaven out."),
        TURN(TE_STEP, 'up'),
        IF(SPLIT, [P('TESSA', 'deadpan', "We're not a squad, \\PN. You've got Badge Fourteen. Go see what spooked Orin's crews.")],
           [P('TESSA', 'smug', "Fourteen badges, coat unsinged. Orin's survey stakes stop ten yards short of that arch.")]),
        TURN(JU_STEP, 'up'),
        P('JUNO', 'neutral', "Ysolde's meeting us at the Reverse Depths landing. East through Noonless Gate, \\PN!"),
        TURN(PRIEST, 'up'),
        N('Synod Lantern-Priest', "Walk steady on inverted stone. Giratina listens to footsteps, not titles."),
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
        ev(SEXTON, (44, 62), page([]), page(ONLY_CANON + [wipe], 'trainer_EMBALMER', 'left', cond=CH14),
           page(ONLY_CANON + sexton_talk, 'trainer_EMBALMER', 'left', cond=AT(1)), page(HIDE, cond=AT(3))),
        extra(JU_ARR[3:], (41, 56), 'JUNO', 'down', CH14, AT(1), cond=NOT_RUIN),
    ] + trigger('RB Hospice forecourt', [(64, 40), (65, 40), (66, 40), (69, 38), (69, 39)], CH14, AT(1), mara) + [
        ev(MARA, (67, 38), page([]), page(ONLY_CANON + mara_after, 'NPC 11', 'down', cond=CH14), page(HIDE, cond=AT(3))),
        extra(BUNDLE[3:], (68, 38), 'pf_road_crate', 'down', CH14, AT(3), cond=NOT_RUIN, hidden=False, through=False),
        extra(JU_MARA[3:], (66, 38), 'JUNO', 'right', CH14, AT(1), cond=NOT_RUIN + ' && !map_flag(:rb_ch14_mara_done)', hidden=False, through=False),
        # the stray from Lake Sallow, if you were there when Ilana's Gardevoir was washing its burn (story_zzz_sightings.py). In the corner by the door, out of the way
        extra(SALLOW_STRAY[3:], (67, 37), 'Followers/MASCHIFF', 'down', CH14, AT(3), cond=NOT_RUIN + ' && map_flag(:rb_ilana_ch7_sallow)', hidden=False, through=False,
              step=True, cmds=[SE('Cries/MASCHIFF'), MV('self', [{'jump': [0, 0]}])]),
    ] + trigger('RB Cathedral steps', [(x, 23) for x in (42, 43, 44, 45)], AT(2), AT(3), bells(True)) + [
        extra(PRIEST[3:], (43, 25), 'trainer_LANTERN_ACOLYTE', 'up', AT(2), AT(3), cond=NOT_RUIN, hidden=False, through=False,        # he'll tell somebody who flew over the steps, too
              cmds=[IF('pfm?(:rb_ch14_bellsteps_done)', [TURN(PRIEST, 'face_player'), N('Synod Lantern-Priest', "Walk steady on inverted stone. Giratina listens to footsteps, not titles.")], bells(False))]),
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
        N('Echo of the Rift', "No Directorate drums reach here. Only the mirror between what broke and what lasts."),
        MV(MIRROR, ['down']), {'wait': 6},
        N('Echo of the Rift', "Fourteen badges, and the Spooky Plate still sleeps. Step onto the glass and answer it."),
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
        # "Giratina actually bowed and let you walk back down that stair?!", in the rewrite: she was down here, and nobody has told her it bowed
        P('JUNO', 'shocked', "\\PN! You're freezing. Did Giratina actually let you walk back down that stair?!"),
        TURN(YS_EX, 'left'),
        P('YSOLDE', 'happy', "The glass rim stopped ringing a minute ago. It folded the Spooky Plate beyond Orin's cranes."),
        TURN(YS_EX, 'up'),
        IF(WARNED, [P('JUNO', 'happy', "Mrs. Mara's whole lane packed warm cots into the crypt! Gravenmoor's ready if they try.")],
           [IF('pf_chose?(:%s, :broadcast_mila)' % GATE, [P('JUNO', 'neutral', "Tessa got the Gate order onto Mila's wire. Crownhaven won't bury this town in the dark.")],
               [IF('pf_chose?(:%s, :seal_quiet)' % GATE,                          # nothing, for a save that was past the hospice before anybody was asked
                   [P('YSOLDE', 'neutral', "The square stayed calm while you held the mirror. Now we deal with Crownhaven cleanly.")])])]),
        P('JUNO', 'happy', "Next stop's east off Noonless, across Slag Mesa to Cogsworth and Magnus's foundry!"),
        P('YSOLDE', 'neutral', "Mind the ash on Slag Mesa, \\PN. Gravenmoor remembers who walked its glass straight."),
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
