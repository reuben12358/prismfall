"""Story reboot, Chapter 6 "The Bitter Runoff": story/55_REBOOT_SCRIPT_CH6.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V155 RB_CH6_STEP, Cap 48, Corvin Gym 6):
  0 Wormwood Lea (634): Juno J1 Field Proof (RIVAL_JUNO 6, canLose=true)                             -> 1
  1 Mirefen (220): Corvin, Maren & Vex lift-strike standoff (FIXER_VEX 3, Corrosive Mire)            -> 2
  2 Mirefen (220): Optional 3 Bone-Char Filter Towers (:sq_mirefen_filters_done) + :ch6_mirefen_strike -> 3 (Gym 6 opens)
  3 Mirefen Gym 6 (233, Corvin): badge hook in 053_StoryReboot.rb                                    -> 4 (V102 = 7)

    python3 -I layouts/story_reboot_ch6.py && python3 -I build.py 634 633 220 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHAKE, FLASH, SHOW, GONE, BUBBLE, TURN, WALK, FADE, BACK_IN, extra      # the stage business

TAG = 'reboot_ch6'
STEP = 'RB_CH6_STEP'
NAMES.update({'JUNO': 'Juno', 'TESSA': 'Tessa', 'CORVIN': 'Corvin', 'MAREN': 'Maren', 'VEX': 'Vex'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH6_STEP >= n
CH6 = {'var': ['STORY_CHAPTER', 6]}


# ---- 634: Wormwood Lea — Juno J1 Field Proof (Scene 6.1) -----------------------------------------------------------
# Tessa comes in at your heels, the two surveyors along the bank from the east with their backs to what they're standing in.
LEA_J, LEA_T, LEA_1, LEA_2, LEA_G, LEA_S = ('RB %s (Lea)' % n for n in ('Juno', 'Tessa', 'Surveyor', 'Junior Surveyor', 'Grimer', 'Surskit'))
AT_YOUR_HEELS = '''e = $game_map.events[%%EV[%s]%%]
d = [2, 4, 6, 8].find { |k| $game_player.passable?($game_player.x, $game_player.y, k) } || 2
e.moveto($game_player.x + { 4 => -1, 6 => 1 }.fetch(d, 0), $game_player.y + { 2 => 1, 8 => -1 }.fetch(d, 0))'''


def wormwood_lea():
    win = [
        P('JUNO', 'happy', "Whoa—you didn't even blink when the mire slowed your switches!"),
        N('Juno', "Corvin's going to have a field day with you—just don't let him talk you into tasting his tea."),
    ]
    lose = [
        P('JUNO', 'neutral', "Swamp footing trips everybody up at first! Hold still—let me patch your partners up."),
        SE('Heal'), {'heal': True},
        P('JUNO', 'happy', "There! Fresh moss salve and clean wraps. You're ready for Mirefen's boardwalks."),
    ]
    scene = [IF('$game_variables[155] == 0', [
        MV('player', ['turn_up']), S(AT_YOUR_HEELS % LEA_T), MV(LEA_T, [{'opacity': 130}, 'wait 2', {'opacity': 255}, 'face_player']),
        SE('Cries/SURSKIT'), MV(LEA_S, [{'jump': [0, 0]}], wait=False), MV(LEA_J, ['turn_down', {'jump': [0, 0]}]),
        P('JUNO', 'happy', "\\PN! Tessa! Don't step on the creek bank—you HAVE to see these silt cores!"),
        MV(LEA_T, ['through_on', {'speed': 4}, {'script': 'moveto($game_player.x, $game_player.y + 1)'}, 'left', 'up 2', 'turn_up', 'through_off']),
        N('Juno', "Lumen's blackout surge dumped brass-sludge straight down the Gutterfall into this basin..."),
        P('JUNO', 'neutral', "...and right beside the dead Plate vein, wild emerald moss and Surskit are ALREADY rebuilding the peat!"),
        TURN(LEA_J, 'right'), MV(LEA_S, ['left', 'turn_down']), {'wait': 8}, TURN(LEA_J, 'face_player'),
        P('TESSA', 'shocked', "Wait—without a Plate humming underneath it? Living soil is knitting itself back together?"),
        P('JUNO', 'happy', "Slowly, messily, and stubbornly—YES! That tears Dr. Solis's neat little chart in half!"),
        N('Juno', "Velmora doesn't wither and die if the Plates rest. The land remembers how to heal itself!"),
        MV(LEA_1, [{'opacity': 255}, {'speed': 4}, 'left 7', 'turn_left'], wait=False), MV(LEA_2, ['wait 3', {'opacity': 255}, {'speed': 4}, 'left 6', 'turn_left']),
        SE('Player bump'), MV(LEA_S, ['through_on', {'jump': [-1, -1]}, 'up', {'opacity': 0}], wait=False), BUBBLE(LEA_J), {'waitmove': True},
        TURN(LEA_J, 'right', wait=False), TURN(LEA_T, 'right', wait=False), TURN('player', 'right'), {'wait': 8},
        N('Directorate Surveyor', "Step off the bank, kids! Directorate Ecological Assessment—official marsh condemnation in progress!"),
        N('Junior Surveyor', "Yeah, pack up the jam jars, sweetheart. Leave hydrology to folks with Crownhaven lapels."),
        N('Directorate Surveyor', "Our resonance meter reads flat zero. This whole mire is clinically dead—prime Zenith reclamation!"),
        TURN(LEA_T, 'up'), TURN(LEA_J, 'down'), {'wait': 14},                     # the two of them look at each other
        P('TESSA', 'deadpan', "...Juno. Do you want the clipboard, or should I handle the boots?"),
        P('JUNO', 'deadpan', "You take the boots, Tessa. I'd hate to rush the hydrology lecture."),
        TURN(LEA_T, 'right', wait=False), MV(LEA_J, ['right', 'turn_right']),
        P('JUNO', 'neutral', "First, your resonance probe reads zero because you left the brass dust-cap screwed onto the tip."),
        P('TESSA', 'deadpan', "Second, that 'clinically dead silt' you're posing in is a live Grimer nesting bed. You're ankle-deep."),
        SE('Anim/Water2'), MV(LEA_G, ['wait 4', {'opacity': 90}, 'wait 3', {'opacity': 180}, 'wait 3', {'opacity': 255}]), SE('Cries/GRIMER'),
        BUBBLE(LEA_2), MV(LEA_2, ['turn_down', {'jump': [0, 0]}, {'jump': [0, 0]}]),
        N('Junior Surveyor', "W-wait—that's not marsh peat?! My pressed trousers—it's bubbling!!"),
        P('JUNO', 'happy', "Third, this 'jam jar' holds spore-moss neutralizing Lumen's copper runoff as we speak. Do keep up."),
        P('TESSA', 'smug', "Also, your lapel pin is upside down. Try the boardwalk next time—less squelching."),
        N('Directorate Surveyor', "Tch—w-we're logging an obstruction memo! Move it, Vance, before it eats through your heels!"),
        MV(LEA_1, ['through_on', {'speed': 5}, 'right 7', {'opacity': 0}], wait=False), MV(LEA_2, ['through_on', {'speed': 5}, {'jump': [1, 0]}, 'right 6', {'opacity': 0}]),
        MV(LEA_G, ['turn_left', 'wait 6', {'opacity': 160}, 'wait 3', {'opacity': 70}, 'wait 3', {'opacity': 0}], wait=False), SE('Anim/Water2'), {'waitmove': True},
        TURN(LEA_J, 'left', wait=False), TURN(LEA_T, 'face_player', wait=False), TURN('player', 'up'), {'wait': 8},
        P('JUNO', 'happy', "...Okay, that felt way too good. Remind me never to get on your bad side, Tessa."),
        P('TESSA', 'happy', "Please. You delivered the dust-cap line without blinking. I barely had to lift a finger."),
        MV(LEA_J, ['left', 'face_player']),
        P('JUNO', 'neutral', "Now—before you drop down to Mirefen, let's see how sharp your team got since Gossamer Wood!"),
        N('Juno', "Marsh grass rewards patience, \\PN. Show me what five badges taught you!"),
        IF('setBattleRule("field", :SWAMP); setBattleRule("canLose"); TrainerBattle.start(:RIVAL_JUNO, "Juno", 6)',
           win, lose),
        P('JUNO', 'serious', "Watch your step at Mirefen's lift-docks—Maren's Nadir crew is on strike and Vex was spotted in the fog."),
        N('Juno', "Corvin's holding his clinic porch together with willpower and carbolic soap. Go lend him a hand!"),
        MV(LEA_T, ['through_on', {'speed': 4}, 'face_player', 'wait 4', 'right 5', {'opacity': 0}], wait=False), MV(LEA_J, ['through_on', 'turn_up', 'wait 4', 'right 3', 'up', {'opacity': 0}]),
        {'waitmove': True}, SETV(1),
    ])]
    t = strips('RB Juno J1 trigger', [(x, 28) for x in range(22, 27)], CH6, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev(LEA_J, (24, 26), page([], 'JUNO', 'down'), page(scene, 'JUNO', 'right', cond=CH6), page(HIDE, cond=AT(1))),
    ] + t + [
        extra(LEA_T[3:], (21, 29), 'TESSA', 'up', CH6, AT(1)),
        extra(LEA_1[3:], (34, 26), 'trainer_SCIENTIST', 'left', CH6, AT(1)),
        extra(LEA_2[3:], (34, 27), 'NPC 21', 'left', CH6, AT(1)),
        extra(LEA_G[3:], (28, 28), 'Followers/GRIMER', 'up', CH6, AT(1), step=True),
        extra(LEA_S[3:], (26, 26), 'Followers/SURSKIT', 'left', CH6, AT(1), hidden=False, step=True),
    ]


# ---- 633: Gutterfall — Bone-Char Filter Tower #1 -------------------------------------------------------------------
def gutterfall():
    clear = [
        SE('Anim/Bubble1'), SE('Cries/GARBODOR'), SHAKE(3, 7, 16), MV('RB Filter Tower 1', ['face_player', {'jump': [0, 0]}, 'wait 4', {'jump': [0, 0]}]),
        IF('Prismfall::Reboot.wild_pair([[:MUK, 45, 0], [:GARBODOR, 46, 0]], :CORROSIVE_MIRE)', [
            SE('Switch'),
            S('pfm_add(:sq_mirefen_filters)'),
            IF('pfm_count(:sq_mirefen_filters) >= 3', [
                S('pfm_set(:sq_mirefen_filters_done)'),
                S('pbReceiveItem(:BLACKSLUDGE)'),
                N('Filter Gauge', "INTAKES RUNNING: 3 OF 3. FLOW TO INFIRMARY: CLEAR."),
            ], [
                IF('pfm_count(:sq_mirefen_filters) == 1', [N('Filter Gauge', "INTAKES RUNNING: 1 OF 3. FLOW TO INFIRMARY: BROWN.")],
                   [N('Filter Gauge', "INTAKES RUNNING: 2 OF 3. FLOW TO INFIRMARY: CLOUDY.")]),
            ]),
            {'selfswitch': ['A', True]},
        ]),
    ]
    return [
        ev('RB Filter Tower 1', (40, 86),
           page([]),
           page(clear, 'Followers/GARBODOR', 'down', cond=AT(2), step=True),
           page(HIDE, cond={'self': 'A'}),
           page(HIDE, cond=AT(3))),      # Claude 12-18: once the docks are called the towers are not a way to a Third Road
    ]


# ---- 220: Mirefen — Infirmary Standoff, Filter Towers #2/#3, Strike Choice, Gym Gate -------------------------------
# Corvin stands between them on his own porch: Maren and two dockers on the canal side, two Directorate inspectors by the wood
# shed, and his patients on the step behind him, coughing.
COR, MAR, VEX_M = 'RB Corvin (Infirmary)', 'RB Maren (Infirmary)', 'RB Vex (Mirefen)'
DOCKERS, INSPECTORS, PATIENTS = (['RB %s %d (Infirmary)' % (w, i) for i in (1, 2)] for w in ('Docker', 'Inspector', 'Wooper'))


def coughs():
    return [SE('Cries/WOOPER')] + [MV(n, ['wait %d' % (4 * i), {'jump': [0, 0]}], wait=False) for i, n in enumerate(PATIENTS)]


def they_go(who, route):                       # in file, down to the boardwalk and off
    return [MV(n, ['through_on', 'wait %d' % (6 * i)] + route + [{'opacity': 0}], wait=False) for i, n in enumerate(who)]


TO_THE_BARGES, TO_THE_DOCKS = ['down 4', 'right 7'], ['down 5', 'left 4']


# What Maren picks up off the boards. One list, so a line can be added to this step without finding the scene.
MANIFEST = [
    S('pfm_set(:rb_ch6_manifest_seen)'),
    P('MAREN', 'angry', "Wait. Their clerk dropped a salvage slip. Harbour seal's dated forty years ago."),
    TURN('RB Corvin (Infirmary)', 'left'), {'wait': 8},
    P('CORVIN', 'surprised', "Saltmere Tide Stone siphon transfer... signatory ink's salt-smeared. Just 'O.'."),
    P('MAREN', 'deadpan', "Someone tapped that stone before the Directorate even had a crest. Keep it dry, doc."),
]


def mirefen():
    standoff = [IF('$game_variables[155] == 1', [
        *WALK(31, 14, 'up', first='x'),
        MV(MAR, ['right']), MV(INSPECTORS[0], ['left']), SE('Player bump'), MV(MAR, [{'jump': [0, 0]}], wait=False), {'wait': 6}, *coughs(), TURN(COR, 'left'), {'wait': 8},
        P('CORVIN', 'deadpan', "If you two keep shouting on my clinic porch, I'm billing both factions for ear-drops."),
        TURN(COR, 'right'), *coughs(),
        P('CORVIN', 'serious', "Keep your voices down—my patients are breathing Zenith's blackout runoff!"),
        *[TURN(n, 'down', wait=False) for n in INSPECTORS],                     # and the inspectors write that down
        P('MAREN', 'angry', 'And Zenith\'s "relief barges" docked with Directorate inspectors counting every crate in Nadir!'),
        N('Maren', "Funny how Crownhaven only finds the stairs to the bottom floor when there's a padlock in their pocket."),
        *[MV(n, [{'jump': [0, 0]}], wait=False) for n in DOCKERS], *[TURN(n, 'left', wait=False) for n in INSPECTORS],
        N('Maren', "My dockers aren't hauling a single barrel until Crownhaven signs clean-water rights in ink!"),
        TURN(COR, 'left'),
        P('CORVIN', 'neutral', "I dislike their brass clipboards as much as you do, Maren. Sadly, coughing Wooper can't breathe principles."),
        MV(MAR, ['right']), MV(INSPECTORS[0], ['dir_fix_on', 'right', 'dir_fix_off']),
        P('MAREN', 'angry', "My crews can't eat Crownhaven's crap, doc! Chains stay on the lift till they blink!"),
        SE('Anim/Water3'), MV(VEX_M, ['through_on', {'opacity': 130}, 'left', {'opacity': 255}, 'left 2', 'turn_left']),
        *[TURN(n, 'right', wait=False) for n in INSPECTORS + DOCKERS + [MAR, 'player']], TURN(COR, 'right'),
        P('VEX', 'smug', "Real touching speech, Maren. Keep the lift chained all night—makes my work under the bog way quieter."),
        P('CORVIN', 'angry', "Vex! Step away from the marsh intakes—the Toxic Plate vein is the only thing keeping this fen stable!"),
        *[MV(n, ['through_on', {'speed': 5}, 'left', 'up', 'turn_right'], wait=False) for n in INSPECTORS[:1]],
        SE('Anim/Bubble1'), SHAKE(4, 7, 22), FLASH(150, 70, 170, 120, 12), *coughs(), MV(MAR, ['left', 'turn_right']),
        P('VEX', 'smug', "Too late, doc! Let's see if Lumen's shiny rookie can swim in corrosive sludge!"),
        IF('setBattleRule("field", :CORROSIVE_MIRE); TrainerBattle.start(:FIXER_VEX, "Vex", 3)', [
            P('VEX', 'angry', "Tch! Fine—keep your stinking bog for an hour!"),
            N('Vex', "Soon as Nadir and Zenith finish chewing each other's throats, I walk right back in!"),
            MV(VEX_M, [{'speed': 5}, 'turn_right', 'right 3', {'opacity': 0}]), SE('Anim/Water3'), TURN(COR, 'face_player'), TURN('player', 'up'),
            P('CORVIN', 'serious', "Much obliged, \\PN. Clean dosing under pressure."),
            MV(MAR, ['turn_left', 'left', 'turn_right'], wait=False),
            # Orin's forty years, step 1 of 4 (PF-78, SCRIPTBOOK 2.1 as rewritten in REVIEW 94; Gemini's words): something is wrong with a date, and nobody
            # is named. The name is smeared. Harlan brings this slip up at the throne if you saw it (:rb_ch6_manifest_seen, story_reboot_ch12.py).
            # The two with the clipboards run past to see what Vex has done to the water, and one of them is holding too many papers. They're out of
            # earshot at the rail while it's read, and then they're back. (Lines that belong to this step go in MANIFEST, below the scene.)
            MV(INSPECTORS[1], ['through_on', {'speed': 4}, 'wait 3', 'down', 'left', 'down 2', 'left 3', 'down 2', 'turn_down'], wait=False),
            MV(INSPECTORS[0], ['through_on', {'speed': 4}, 'down 3', 'left 3']), SE('GUI storage put down'), MV(INSPECTORS[0], ['left', 'down 2', 'turn_down'], wait=False), {'wait': 8},
            SE('GUI storage pick up'), MV(MAR, ['right', 'turn_right']), TURN('player', 'left'),
            *MANIFEST,
            MV(MAR, ['left', 'turn_right'], wait=False), MV(INSPECTORS[0], ['up 2', 'right 4', 'up 2', 'right', 'turn_left', {'speed': 3}], wait=False),
            MV(INSPECTORS[1], ['up 2', 'right 3', 'up 2', 'right', 'up', 'turn_left', {'speed': 3}], wait=False), TURN('player', 'up'),
            N('Corvin', "Annoyingly, Vex's diagnosis is right—if Maren and the Zenith convoy don't settle by dusk..."),
            N('Corvin', "...the runoff swamps my intakes and the Toxic Plate fractures straight into Orin's lap."),
            TURN(COR, 'face_player'),
            P('CORVIN', 'neutral', "There IS a remedy, if you've got strong boots: three Bone-Char Filter Towers sit clogged around Mirefen."),
            N('Corvin', "Flush all three grates, and I can broker a Third Road—clean water without Zenith's collars."),
            P('CORVIN', 'deadpan', "Otherwise, come tell me which stubborn party gets the docks before my last patient turns purple."),
            SETV(2),
        ]),
    ])]

    strike_branch = [
        S('pf_choose(:ch6_mirefen_strike, :strike)'),
        *[TURN(n, 'right', wait=False) for n in DOCKERS], *they_go(INSPECTORS, TO_THE_BARGES), *[MV(n, [{'jump': [0, 0]}, 'wait 4', {'jump': [0, 0]}], wait=False) for n in DOCKERS], {'waitmove': True},
        MV(MAR, ['right', 'turn_right']), TURN(COR, 'left'),
        P('MAREN', 'happy', "You stood with the bottom floor when it counted, \\PN. Nadir doesn't forget a debt."),
        N('Maren', "Flash our chalk-marks when you hit Underveil later—doors open for folks who don't sell us out."),
        SE('Earth4'), SHAKE(3, 6, 24), SE('Anim/Bubble2'), *coughs(), MV(COR, ['turn_down', 'wait 8', 'face_player']),
        P('CORVIN', 'sad', "The docks stay free—and while we held the steps, Vex's crew tapped the south vein. The Toxic Plate is gone."),
        P('CORVIN', 'neutral', "Bitter medicine, \\PN. My Gym doors are open on the east boardwalk—come earn Badge Six."),
        *they_go(DOCKERS, TO_THE_DOCKS), MV(MAR, ['through_on', 'left'] + TO_THE_DOCKS + [{'opacity': 0}], wait=False), MV(COR, ['turn_up', 'wait 10']), *FADE, SETV(3), *BACK_IN,
    ]
    convoy_branch = [
        S('pf_choose(:ch6_mirefen_strike, :convoy)'),
        *they_go(INSPECTORS, TO_THE_BARGES), *[TURN(n, 'left', wait=False) for n in DOCKERS], MV(MAR, ['right', 'turn_right']),
        P('MAREN', 'angry', "Figures! Another Crownhaven badge-clipper signing away our lifts for a pat on the head!"),
        N('Maren', "Remember this dock if you ever come begging in Underveil, rookie—you just torched the bridge."),
        *they_go(DOCKERS, TO_THE_DOCKS), MV(MAR, ['through_on', 'wait 4', 'left'] + TO_THE_DOCKS + [{'opacity': 0}]), TURN(COR, 'left'), {'wait': 10}, SE('Anim/Water1'), TURN(COR, 'face_player'),
        P('CORVIN', 'sad', "The convoy flushed the basin in an hour—and Directorate inspectors crated the Toxic Plate before the foam settled."),
        P('CORVIN', 'deadpan', "Efficient, tidy, and permanently expensive. My Gym doors are open on the east boardwalk."),
        MV(COR, ['turn_up', 'wait 10']), *FADE, SETV(3), *BACK_IN,
    ]
    third_branch = [
        S('pf_choose(:ch6_mirefen_strike, :third_road)'),
        P('CORVIN', 'happy', "Hear that hum? All three bone-char towers are pulling crystal-clear!"),
        *[MV(n, [{'jump': [0, 0]}], wait=False) for n in PATIENTS], MV(INSPECTORS[0], ['left', 'turn_left']), TURN(COR, 'right'), SE('Potion'), MV(INSPECTORS[0], ['wait 16', {'jump': [0, 0]}]),
        *they_go(INSPECTORS, [{'speed': 5}] + TO_THE_BARGES), {'waitmove': True}, TURN(COR, 'face_player'),
        P('CORVIN', 'deadpan', "I just handed Zenith's lead inspector a cup of filtered mire water to sign our receipt. He forgot his umbrella."),
        *[MV(n, [{'jump': [0, 0]}, 'wait 4', {'jump': [0, 0]}], wait=False) for n in DOCKERS], MV(MAR, ['right', 'turn_right']),
        P('MAREN', 'happy', "Clean water, open lifts, AND zero Crownhaven collars? Hah—you've got sharper hands than half my brokers!"),
        N('Maren', "Alright, rookie—you earned Nadir's door-key too. Neither Zenith nor Vex has a foothold left here!"),
        P('CORVIN', 'neutral', "The Toxic Plate rests undisturbed below. My Gym doors are open on the east boardwalk—earn Badge Six!"),
        *they_go(DOCKERS, TO_THE_DOCKS), MV(MAR, ['through_on', 'left'] + TO_THE_DOCKS + [{'opacity': 0}], wait=False), MV(COR, ['turn_up', 'wait 10']), *FADE, SETV(3), *BACK_IN,
    ]

    corvin_choice = [
        SE('Player bump'), *[MV(n, [{'jump': [0, 0]}], wait=False) for n in INSPECTORS + [MAR]], {'wait': 8}, TURN(COR, 'left'), {'wait': 6}, TURN(COR, 'face_player'),
        P('CORVIN', 'serious', "The tide's turning and my tonic kettle's nearly dry, \\PN. How do we break this deadlock?"),
        IF('pfm?(:sq_mirefen_filters_done)',
           [CH(["Open the Bone-Char Filter Towers",
                "Back Maren's dock strike",
                "Back Zenith's relief convoy",
                "Wait—I need a moment."],
               [third_branch, strike_branch, convoy_branch, []], cancel=3)],
           [CH(["Back Maren's dock strike",
                "Back Zenith's relief convoy",
                "Wait—I'll check the 3 Filter Towers first."],
               [strike_branch, convoy_branch,
                [P('CORVIN', 'neutral', "Good instinct. One intake sits up by the Gutterfall lift; two more line Mirefen's west and south wharves.")]],
               cancel=2)]),
    ]

    def mk_tower(idx, at):
        cmds = [
            SE('Anim/Bubble1'), SE('Cries/MUK'), SHAKE(3, 7, 16), MV('RB Filter Tower %d' % idx, ['face_player', {'jump': [0, 0]}, 'wait 4', {'jump': [0, 0]}]),
            IF('Prismfall::Reboot.wild_pair([[:MUK, 46, 0], [:GARBODOR, 47, 0]], :CORROSIVE_MIRE)', [
                SE('Switch'),
                S('pfm_add(:sq_mirefen_filters)'),
                IF('pfm_count(:sq_mirefen_filters) >= 3', [
                    S('pfm_set(:sq_mirefen_filters_done)'),
                    S('pbReceiveItem(:BLACKSLUDGE)'),
                    N('Filter Gauge', "INTAKES RUNNING: 3 OF 3. FLOW TO INFIRMARY: CLEAR."),
                ], [
                    IF('pfm_count(:sq_mirefen_filters) == 1', [N('Filter Gauge', "INTAKES RUNNING: 1 OF 3. FLOW TO INFIRMARY: BROWN.")],
                   [N('Filter Gauge', "INTAKES RUNNING: 2 OF 3. FLOW TO INFIRMARY: CLOUDY.")]),
                ]),
                {'selfswitch': ['A', True]},
            ]),
        ]
        return ev('RB Filter Tower %d' % idx, at,
                  page([]),
                  page(cmds, 'Followers/MUK', 'down', cond=AT(2), step=True),
                  page(HIDE, cond={'self': 'A'}),
                  page(HIDE, cond=AT(3)))   # Claude 12-18: after the choice a cleared tower said "talk to Corvin" for a road no longer on offer

    t = strips('RB Mirefen standoff', [(x, 14) for x in range(29, 34)], AT(1), standoff)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))

    gym_shut = [
        N('Gym Door Slate', "CORVIN MOTT — INFIRMARY DUTY. Settle the dock dispute outside the Infirmary first."),
        BACK,
    ]
    return [
        ev('RB Corvin (Infirmary)', (31, 13),
           page([], 'CORVIN', 'down'),
           page(standoff, 'CORVIN', 'down', cond=AT(1)),
           page(corvin_choice, 'CORVIN', 'down', cond=AT(2)),
           page(HIDE, cond=AT(3))),
        ev('RB Maren (Infirmary)', (28, 13),
           page([]),
           page(standoff, 'MAREN', 'right', cond=AT(1)),
           page([P('MAREN', 'neutral', "Corvin's got a decent spine, even if he smells like boiled hemlock."),
                 P('MAREN', 'angry', "Talk to him when you've got the nerve to call who runs these docks, rookie.")],
                'MAREN', 'right', cond=AT(2)),
           page(HIDE, cond=AT(3))),
        extra(VEX_M[3:], (37, 13), 'VEX', 'left', AT(1), AT(2)),
        extra(DOCKERS[0][3:], (29, 12), 'trainer_SAILOR', 'right', AT(1), AT(3), hidden=False), extra(DOCKERS[1][3:], (27, 14), 'trainer_HIKER', 'right', AT(1), AT(3), hidden=False),
        extra(INSPECTORS[0][3:], (33, 13), 'trainer_MERIDIAN_AGENT_M', 'left', AT(1), AT(3), hidden=False), extra(INSPECTORS[1][3:], (33, 12), 'trainer_MERIDIAN_AGENT_F', 'left', AT(1), AT(3), hidden=False),
        extra(PATIENTS[0][3:], (30, 12), 'Followers/WOOPER', 'down', AT(1), AT(3), hidden=False, step=True), extra(PATIENTS[1][3:], (32, 12), 'Followers/WOOPER', 'down', AT(1), AT(3), hidden=False, step=True),
        mk_tower(2, (12, 22)),
        mk_tower(3, (25, 34)),
        ev('RB Gym door slate', (37, 31),
           page(gym_shut, cond=CH6, trigger='touch', through=True),
           page([], cond=AT(3), through=True)),
    ] + t


def main():
    SL.patch('634_wormwood_lea.yaml', 634, wormwood_lea(), tag=TAG)
    SL.patch('633_the_gutterfall.yaml', 633, gutterfall(), tag=TAG)
    SL.patch('220_mirefen.yaml', 220, mirefen(), tag=TAG)
    print('story_reboot_ch6: 634, 633, 220 patched cleanly')


if __name__ == '__main__':
    main()
