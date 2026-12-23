"""Story reboot, Chapter 11 "Stormwatch Spire": story/60_REBOOT_SCRIPT_CH11.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V160 RB_CH11_STEP, Cap 67, Odessa Gym 11):
  0 Anchorhold (730) -> Airship Windcutter Deck (733): Dr. Solis mid-air boarding battle
    (DOCTOR_SOLIS 1, Mountain) -> lands on Skyreach Mast Ward (320)                                 -> 1
  1 Skyreach Mast Ward (320): Odessa & Roman's evacuation & deadpan joint-slay vs Mandate
    air-marshals outside Gym -> cuts to Playable POV #3 MILA (Loadout 8) on Stormwatch Spire
    744 -> 745 -> 746 Roof vs FIXER_VEX 4 -> returns to 320                                         -> 2 (Gym 11 opens)
  2 Skyreach Gym 11 (333, Odessa): badge hook in 053_StoryReboot.rb                                 -> 3 (V102 = 12)

Side content:
  - Travelling Octave #5 (Jolteon Specialist, Map 324 Skybridge Ward) -> banks :THUNDERSTONE.

    python3 -I layouts/story_reboot_ch11.py && python3 -I build.py 730 733 320 324 744 746 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHAKE, FLASH, BUBBLE, TURN, WALK, extra      # the stage business

TAG = 'reboot_ch11'
STEP = 'RB_CH11_STEP'
NAMES.update({'SOLIS': 'Dr. Solis', 'MILA': 'Mila', 'ODESSA': 'Odessa', 'ROMAN': 'Roman', 'VEX': 'Vex'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH11_STEP >= n
CH11 = {'var': ['STORY_CHAPTER', 11]}
INTER8 = {'var': ['INTERLUDE_ACTIVE', 8]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]


# ---- 730: Anchorhold — Airship Windcutter Boarding -----------------------------------------------------------------
def anchorhold():
    board = [
        N('Windcutter Captain', "War-sleds are already clanking down the glacier behind you! Odessa's clipper is the last hull flying out."),
        N('Windcutter Captain', "Lines are hot and the gale's holding—ready to board the Windcutter for Skyreach, \\PN?"),
        CH(['Board the Windcutter for Skyreach.', 'Give me a minute.'],
           [[SE('Door enter')] + BLACK + [{'transfer': {'map': 733, 'x': 11, 'y': 11, 'dir': 'right'}}], []], cancel=1),
    ]
    return [
        ev('RB Windcutter Boarding', (27, 13),
           page([]),
           page(board, 'NPC 10', 'down', cond=CH11),
           page([N('Windcutter Captain', "Skyreach ferries are running on Odessa's courier schedule. Keep your goggles strapped!")], 'NPC 10', 'down', cond=AT(1))),
    ]


# ---- 733: Airship Windcutter Deck — Dr. Solis Boarding Battle (Scene 11.1) -----------------------------------------
SOLIS_D, MILA_D, PORYGON, BOARDERS = 'RB Solis (Deck)', 'RB Mila (Deck)', 'RB Porygon-Z (Deck)', ['RB Boarder %d (Deck)' % i for i in (1, 2)]


def windcutter():
    scene = [IF('$game_variables[160] == 0', FADEIN + [
        SE('Anim/Wind1'), SHAKE(4, 5, 40), MV(MILA_D, [{'jump': [0, 0]}, 'turn_right'], wait=False), MV('player', ['turn_right']), {'waitmove': True},
        P('MILA', 'shocked', "Hold the rail—Directorate interceptor off starboard! Who flies into a sixty-knot crosswind like that?!"),
        SE('Fly'), SHAKE(5, 9, 14), *[MV(n, ['through_on', 'wait %d' % (3 * i), {'opacity': 255}, {'jump': [-3, 0]}, 'turn_left'], wait=False) for i, n in enumerate(BOARDERS)],
        MV(SOLIS_D, ['through_on', 'wait 8', {'opacity': 255}, {'jump': [-4, 0]}, 'wait 4', 'left 4', 'turn_left']), SE('Cries/PORYGONZ'),
        MV(PORYGON, ['through_on', {'opacity': 120}, 'left 4', {'opacity': 255}, 'left 4', 'turn_left']), {'wait': 6},
        P('SOLIS', 'neutral', "Good afternoon, \\PN. Excuse the unscheduled boarding—the turbulence at this ceiling is quite bracing."),
        P('SOLIS', 'serious', "Director Orin would prefer Tessa's incomplete Ossuary rubbings did not reach Skyreach's broadcast tower."),
        N('Dr. Solis', "Broadcast half-understood ruin texts to seven frightened kingdoms, and you will ignite a border war by dusk."),
        P('SOLIS', 'neutral', "Hand over the folio peacefully, and my escort will guide your clipper safely into Zenith airspace."),
        SE('Anim/Wind1'), SHAKE(3, 5, 24), MV(MILA_D, ['right', 'turn_right']),
        P('MILA', 'angry', "Ignite a war?! You just woke a sea god under Lake Rime and wrote it down as FIELD DATA!"),
        P('MILA', 'serious', "Not a chance, Doc! Crownhaven's spent ten years burying the truth—you're not shutting us up in mid-air!"),
        P('SOLIS', 'serious', "Pity. I had hoped reason might prevail at altitude. Very well—let us collect a second dataset."),
        IF('setBattleRule("field", :MOUNTAIN); EliteBattle.set(:nextBattleBack, :SKY) if defined?(EliteBattle); TrainerBattle.start(:DOCTOR_SOLIS, "Dr. Solis", 1)', [
            P('SOLIS', 'shocked', "...Fascinating. Your team's oxygen-thin adaptation exceeds every projection in my ledger."),
            P('SOLIS', 'serious', "My propulsion fins are icing over—retreating. Enjoy the clouds while Skyreach's airspace remains open."),
            SE('Anim/Ice5'), *[MV(n, ['through_on', 'turn_right', {'speed': 4}, 'right 3', {'jump': [3, 0]}, {'opacity': 0}], wait=False) for n in BOARDERS],
            MV(PORYGON, ['through_on', 'wait 6', 'turn_right', {'speed': 4}, 'right 6', {'opacity': 0}], wait=False),
            MV(SOLIS_D, ['through_on', 'wait 4', 'turn_right', 'right 5', 'turn_left', 'wait 10', {'jump': [3, 0]}, {'opacity': 0}]), SE('Fly'), SHAKE(4, 6, 20), {'waitmove': True},
            P('MILA', 'happy', "Ha! Let her chew on that dataset! Look ahead, \\PN—Skyreach's brass masts are breaking through the fog!"),
            SETV(1),
        ] + BLACK + [{'transfer': {'map': 320, 'x': 20, 'y': 32, 'dir': 'up'}}] + FADEIN),
    ])]
    return [
        ev('RB Solis Boarding', (1, 1), page([]), page(scene, cond=CH11, trigger='autorun'), page(HIDE, cond=AT(1))),
        extra(SOLIS_D[3:], (26, 11), 'SOLIS', 'left', CH11, AT(1)),
        extra(PORYGON[3:], (25, 10), 'Followers/PORYGONZ', 'left', CH11, AT(1), step=True),
        extra(BOARDERS[0][3:], (25, 9), 'trainer_MERIDIAN_AGENT_M', 'left', CH11, AT(1)), extra(BOARDERS[1][3:], (25, 12), 'trainer_MERIDIAN_AGENT_F', 'left', CH11, AT(1)),
        ev('RB Mila (Deck)', (12, 12), page([]), page([], 'MILA', 'right', cond=CH11), page(HIDE, cond=AT(1))),
    ]


# ---- 320: Skyreach Mast Ward — Odessa & Roman Joint-Slay Beat + Cut to Mila POV (Scene 11.2) -----------------------
# The skiffs are loading behind you; Odessa is on the gym steps with Roman next to her. The two marshals come up from both sides
# of the terrace, and leave faster.
ODE, MIL_E, ROM_E, MAR_A, MAR_B = 'RB Odessa (Evac)', 'RB Mila (Evac)', 'RB Roman (Evac)', 'RB Air-Marshal A', 'RB Air-Marshal B'
KILO, WEAV, LEAVING = 'RB Kilowattrel (Evac)', 'RB Weavile (Evac)', ['RB Passenger %d (Evac)' % i for i in (1, 2, 3)]


def skyreach_mast():
    evac = [IF('$game_variables[160] == 1 && !pf_interlude?', [
        *WALK(20, 13, 'up', first='x'), SE('Ferry Foghorn'), *[MV(n, ['through_on', 'wait %d' % (7 * i), {'speed': 4}, 'left 11', {'opacity': 0}], wait=False) for i, n in enumerate(LEAVING)],
        TURN(ODE, 'left'), {'wait': 14}, TURN(ODE, 'down'),
        P('ODESSA', 'happy', "Welcome to Skyreach, \\PN! Watch your boots—Mandate warrants are blowing up the Tetherline like gulls."),
        P('ODESSA', 'serious', "I'm scrambling civilian skiffs off the lower decks before Crownhaven tries to lock my gantries."),
        BUBBLE(MIL_E, 3), {'wait': 10}, MV(MIL_E, ['dir_fix_on', 'left', 'dir_fix_off', 'turn_right']), TURN(ROM_E, 'left'),
        P('MILA', 'shocked', "Wait—ROMAN?! What on earth are YOU doing standing beside Warden Odessa?!"),
        P('ROMAN', 'deadpan', "Relax, Frostwick. I'm not here for a reunion hug. I just prefer my skyways un-drowned."),
        P('ODESSA', 'happy', "Easy, kid. He talks like a cranky tax auditor, but he cleared three civilian piers before breakfast."),
        SE('Player jump'), MV(MAR_A, ['through_on', {'opacity': 255}, {'speed': 4}, 'right 3', 'up'], wait=False), MV(MAR_B, ['through_on', {'opacity': 255}, {'speed': 4}, 'left 4', 'up']),
        TURN('player', 'down'), *[TURN(n, 'down', wait=False) for n in (ODE, MIL_E, ROM_E)],
        N('Air-Marshal Vance', "HALT, CITIZENS! Directorate Flight Authority! Step clear of the Gym terrace immediately!"),
        MV(MAR_B, [{'jump': [0, 0]}]),
        N('Air-Marshal Cragg', "You're looking at top graduates of Crownhaven's Sky-Guard! Sixty combined flight hours of elite—"),
        P('ODESSA', 'deadpan', "Sixty hours combined? Cute. That's almost a slow Tuesday up here."),
        P('ROMAN', 'deadpan', "Thirty each. Assuming neither of them got airsick on the Tetherline lift."),
        MV(MAR_A, [{'jump': [0, 0]}, {'jump': [0, 0]}]),
        N('Air-Marshal Vance', "How DARE—we have regulation brass megaphones AND stamped impound warrants! Stand down or—"),
        TURN(ODE, 'right'), TURN(ROM_E, 'left'),
        P('ODESSA', 'smug', "Left collar or right collar, city boy?"),
        P('ROMAN', 'smug', "I'll take the one waving the clipboard. You take the louder one."),
        TURN(ODE, 'down', wait=False), TURN(ROM_E, 'down'), TURN('player', 'down'),
        SE('Fly'), SE('Cries/KILOWATTREL'), MV(KILO, ['through_on', {'opacity': 255}, {'speed': 6}, 'right 10', {'opacity': 0}], wait=False), {'wait': 6},
        SE('Anim/gust'), SHAKE(4, 9, 14), MV(MAR_A, [{'jump': [-1, 1]}, 'turn_up']), {'wait': 6},
        SE('Cries/WEAVILE'), MV(WEAV, ['through_on', {'opacity': 255}, {'speed': 6}, 'down', 'left', 'down 2', 'turn_up']), SE('Anim/Slash'), FLASH(255, 255, 255, 170, 6), MV(MAR_B, [{'jump': [1, 1]}, 'turn_up']), {'wait': 8},
        N('Air-Marshal Vance', "GAAH—MY HAT! MY WARRANT—IT'S BLOWING STRAIGHT INTO ISENMAR!!"),
        N('Air-Marshal Cragg', "WAIT—MY MEGAPHONE'S IN TWO HALVES! TACTICAL DESCENT—RETREAT!!"),
        MV(MAR_A, ['through_on', {'speed': 5}, 'left 4', 'down 4', {'opacity': 0}], wait=False), MV(MAR_B, ['through_on', {'speed': 5}, 'down 3', 'left 6', 'down', {'opacity': 0}], wait=False),
        MV(WEAV, ['up 2', 'right', 'up', {'opacity': 0}]), {'waitmove': True}, TURN('player', 'up'), TURN(ODE, 'right', wait=False), TURN(ROM_E, 'left'),
        P('ODESSA', 'happy', "Crisp tailwind, clean clip. Ten out of ten form."),
        TURN(ROM_E, 'face_player'),
        P('ROMAN', 'deadpan', "Sloppy dismount from the loud one. Seven out of ten. Do try to keep up, \\PN."),
        P('MILA', 'shocked', "...Did you two just bounce two Mandate Marshals off the terrace without breaking stride?!"),
        TURN(ROM_E, 'left'), TURN(MIL_E, 'right'),
        P('ROMAN', 'smug', "Don't look so impressed, Frostwick. I'll keep the lower skybridge quiet—you have a spire to climb."),
        MV(ROM_E, ['through_on', 'down', 'right 5', {'opacity': 0}], wait=False), MV(MIL_E, ['right']), TURN(ODE, 'left'),
        P('MILA', 'serious', "Warden Odessa, give me Stormwatch Spire! I'll broadcast Tessa's proof to all seven kingdoms while \\PN fights you!"),
        SE('Player jump'), MV(MIL_E, [{'jump': [0, 0]}]), SE('GUI storage pick up'),
        P('ODESSA', 'happy', "Bold kid. Catch my master roof key—and watch your tail, Vex's crew was sniffing around the Skybridge lift!"),
        P('MILA', 'angry', "Vex can eat a Blizzard if he touches my relay! Hold the deck, \\PN—I'm going up!"),
        MV(MIL_E, ['through_on', {'speed': 5}, 'down', 'left 5', 'down 3', {'opacity': 0}]),
    ] + BLACK + [
        S('pfm_card(:PF_RB_MILA_CARD, "SIDE STORY — STORMWATCH SPIRE", "MILA")'),
        S('pf_interlude_start(8)'),
        {'transfer': {'map': 744, 'x': 10, 'y': 22, 'dir': 'up'}},
    ])]
    return [
        ev('RB Odessa (Evac)', (20, 12), page([]), page(evac, 'ODESSA', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Mila (Evac)', (19, 12), page([]), page(evac, 'MILA', 'right', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Roman (Evac)', (21, 12), page([]), page(evac, 'ROMAN', 'left', cond=AT(1)), page(HIDE, cond=AT(2))),
        extra(MAR_A[3:], (16, 15), 'trainer_MERIDIAN_AGENT_M', 'right', AT(1), AT(2)), extra(MAR_B[3:], (25, 15), 'trainer_MERIDIAN_AGENT_F', 'left', AT(1), AT(2)),
        extra(KILO[3:], (13, 14), 'Followers/KILOWATTREL', 'right', AT(1), AT(2), step=True), extra(WEAV[3:], (22, 12), 'Followers/WEAVILE', 'down', AT(1), AT(2), step=True),
        *[extra(n[3:], at, sp, 'left', AT(1), AT(2), hidden=False) for n, at, sp in zip(LEAVING, ((23, 15), (25, 14), (25, 15)), ('NPC 04', 'NPC 25', 'trainer_TWINS'))],
        ev('RB Gym door slate', (20, 13),
           page(evac, cond=AT(1), trigger='touch', through=True),
           page([], cond=AT(2), through=True)),
    ]


# ---- 744: Stormwatch Spire 1F — Mila POV Intro ---------------------------------------------------------------------
def spire_1f():
    intro = FADEIN + [
        P('MILA', 'serious', "Alright... Tessa's rubbings tucked dry, Gran's stove pin on my collar. Two flights to the roof switchboard."),
        P('MILA', 'happy', "Hear that gale outside, Frosmoth? Feels just like Frostwick's ridge. Stay sharp—let's climb!"),
        {'selfswitch': ['A', True]},
    ]
    return [
        ev('RB Mila POV Start', (10, 22),
           page([]),
           page(intro, cond=INTER8, trigger='autorun'),
           page(HIDE, cond={'self': 'A'})),
    ]


# ---- 746: Stormwatch Spire Roof — Mila vs Vex at Switchboard (Scene 11.3) ------------------------------------------
VEX_S, LIE, FRO = 'RB Vex (Spire)', 'RB Liepard (Spire)', 'RB Frosmoth (Spire)'


def spire_roof():
    scene = [IF('pf_interlude?(8) && $game_variables[160] == 1', [
        *WALK(17, 22, 'up', first='x'), SE('Anim/metal'), SHAKE(2, 9, 8), {'wait': 10}, SE('Anim/metal'), SHAKE(2, 9, 8), {'wait': 8}, SE('Cries/LIEPARD'), TURN(LIE, 'down'), {'wait': 8}, TURN(VEX_S, 'down'),
        P('VEX', 'smug', "Well, well—the frost-kid from the ridge! All by yourself without your shiny circuit escort?"),
        P('VEX', 'smug', "Figured I'd clamp a siphon onto Skyreach's Sky Plate relay while Odessa's busy playing ferry captain!"),
        MV('player', [{'jump': [0, 0]}]),
        P('MILA', 'angry', "Get your greasy hands off that switchboard, Vex! I didn't hike out of a whiteout to watch you mute seven kingdoms!"),
        P('MILA', 'serious', "Crownhaven treated Frostwick like a footnote my whole life. Tonight EVERY receiver in Velmora hears the truth!"),
        P('VEX', 'angry', "Big mouth for a kid standing on an icy roof! Fine—let's see if your frost holds up in a stormfront!"),
        IF('setBattleRule("field", :STORMFRONT); setBattleRule("canLose"); TrainerBattle.start(:FIXER_VEX, "Vex", 4)', [], []),
        SE('Cries/FROSMOTH'), MV(FRO, ['through_on', {'opacity': 255}, {'jump': [0, -1]}, 'turn_right']),
        SE('Anim/Blizzard'), FLASH(190, 225, 255, 220, 16), SHAKE(4, 8, 24), MV(VEX_S, ['dir_fix_on', {'jump': [1, 0]}, 'dir_fix_off', 'turn_down'], wait=False), MV(LIE, [{'speed': 5}, 'through_on', 'right 2', {'opacity': 0}]), {'wait': 12},
        P('MILA', 'angry', "Frosmoth—BLIZZARD right onto the siphon clamp! Now flip Odessa's master relay!"),
        SE('Phone'), {'wait': 10},
        N('Broadcast Relay', "Tessa's Ossuary proofs surge live across every Velmora receiver—from Ferrow's docks to Ashkaar's forts!"),
        P('VEX', 'shocked', "Crazy frost-brat! You just froze my siphon clean through the housing!"),
        P('VEX', 'angry', "Laugh while you can! Orin's already hijacking the carrier wave—by midnight you're ALL wanted fugitives!"),
        MV(VEX_S, ['through_on', {'speed': 5}, 'right', 'down', 'right 5', {'opacity': 0}]),
    ] + BLACK + [
        S('pf_interlude_end'),
        SETV(2),
        {'transfer': {'map': 320, 'x': 20, 'y': 14, 'dir': 'up'}},
    ] + FADEIN + [
        P('ODESSA', 'happy', "Mila's broadcast hit every mast in Velmora like a thunderclap! Half the region's finally wide awake."),
        P('ODESSA', 'serious', "Of course, Orin stole the frequency thirty seconds later to brand our whole crew Mandate fugitives."),
        P('ODESSA', 'smug', "Good thing you fly well under pressure. Step inside Skyreach Gym—you still owe me a Doubles match for Badge Eleven!"),
    ])]
    t = strips('RB Switchboard clash', [(x, 22) for x in (16, 17, 18)], INTER8, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev(VEX_S, (17, 20), page([]), page(scene, 'VEX', 'up', cond=INTER8), page(HIDE, cond=AT(2))),
        extra(LIE[3:], (18, 20), 'Followers/LIEPARD', 'up', INTER8, AT(2), hidden=False, step=True), extra(FRO[3:], (16, 23), 'Followers/FROSMOTH', 'up', INTER8, AT(2), step=True),
    ] + t


# ---- 324: Skybridge Ward — Travelling Octave #5 (Jolteon Specialist) -----------------------------------------------
def skybridge():
    talk = [IF('pfm?(:rb_octave5_done)',
               [N('Octave Singer (Gale)', "Your Thunder Stone is banked with our sixth voice. Fly fast and stay ahead of the squall!")],
               [N('Octave Singer (Gale)', "Up on the skybridge the static hums in your teeth. Think your squad can outpace my Jolteon?"),
                CH(['Accept the Gale test.', 'Not yet.'],
                   [[IF('Prismfall::Reboot.wild_pair([[:JOLTEON, 66, 0]], :STORMFRONT)',
                        [N('Octave Singer (Gale)', "Lightning tempo! Not a wasted beat—I've banked a Thunder Stone for the Octave's gift Eevee."),
                         S('Prismfall::Reboot.octave_bank(5, :THUNDERSTONE)'),
                         S('pfm_set(:rb_octave5_done)')],
                        [N('Octave Singer (Gale)', "Too quick in the crosswind—catch your footing and try again.")])],
                    []], cancel=1)])]
    return [ev('RB Octave #5 (Gale)', (26, 13), page(talk, 'trainer_OCTAVE_SINGER', 'down'))]


def main():
    SL.patch('730_anchorhold.yaml', 730, anchorhold(), tag=TAG)
    SL.patch('733_airship_windcutter_deck.yaml', 733, windcutter(), tag=TAG)
    SL.patch('320_skyreach_mast_ward.yaml', 320, skyreach_mast(), tag=TAG)
    SL.patch('324_skyreach_skybridge_ward.yaml', 324, skybridge(), tag=TAG)
    SL.patch('744_stormwatch_spire_1f.yaml', 744, spire_1f(), tag=TAG)
    SL.patch('746_stormwatch_spire_roof.yaml', 746, spire_roof(), tag=TAG)
    print('story_reboot_ch11: 730, 733, 320, 324, 744, 746 patched cleanly')


if __name__ == '__main__':
    main()
