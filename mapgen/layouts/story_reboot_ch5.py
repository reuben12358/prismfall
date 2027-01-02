"""Story reboot, Chapter 5 "Old Ink Under Sand": story/54_REBOOT_SCRIPT_CH5.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V154 RB_CH5_STEP, Cap 44, Sahar Gym 5):
  0 Sunbleach Flats (613): Roman's Wall (RIVAL_ROMAN 1, intentional wall, canLose=true)             -> 1
  1 Elector's Palace Mural Gallery (207): Dr. Solis & Tessa at Mural III (six-month survey seal)   -> 2
  2 Duneholt Gym 5 (213, Sahar): badge hook in 053_StoryReboot.rb                                   -> 3
  3 Ossuary of Dunes Script Vault (625): Unown frieze & Solis's Jewel of Life confession           -> 4 (V102 = 6)

Side content:
  - Travelling Octave #2 (Espeon Specialist, Map 606 Temple of the Noon Sun) -> banks :SUNSTONE.

    python3 -I layouts/story_reboot_ch5.py && python3 -I build.py 613 200 207 625 606 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHAKE, FLASH, GONE, BUBBLE, TURN, WALK, extra      # the stage business

TAG = 'reboot_ch5'
STEP = 'RB_CH5_STEP'
NAMES.update({'ROMAN': 'Roman', 'TESSA': 'Tessa', 'SOLIS': 'Dr. Solis', 'SAHAR': 'Sahar'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH5_STEP >= n
CH5 = {'var': ['STORY_CHAPTER', 5]}


# ---- 613: Sunbleach Flats — Roman's Wall (Scene 5.1) ---------------------------------------------------------------
ROM_W, WEA_W = 'RB Roman', 'RB Roman Weavile'


def sunbleach():
    win = [
        P('ROMAN', 'serious', "...Hmph. You actually read the switch-ins instead of panicking."),
        N('Roman', "Even baited Weavile without burning your anchor. Not bad for a coast rookie."),
        P('ROMAN', 'neutral', "Good. At least one person off Ferrow's ferry actually belongs on this circuit."),
        N('Roman', "Duneholt's just past the sandgate. Tell Sahar the canyons are humming—her caravans are rattled."),
        P('ROMAN', 'smug', "Oh—and don't let the Elector's pretty tiles lull you to sleep. Someone in a clean coat beat us both here."),
    ]
    lose = [
        P('ROMAN', 'smug', "Told you. Lumen wasn't a fluke—you're still half a step slow for the inner circuit."),
        N('Roman', "Here. Patch your roster up—I want a real match next time, not a charity sweep."),
        MV(ROM_W, ['down']), SE('GUI storage pick up'), SE('Heal'), {'heal': True}, MV(ROM_W, ['up', 'turn_down']),
        P('ROMAN', 'neutral', "Go earn Badge Five off Sahar and figure out what your sixth slot is actually for."),
        N('Roman', "Next time we cross paths, I'm not pulling punches early."),
    ]
    scene = [IF('$game_variables[154] == 0', [
        *WALK(55, 5, 'up', first='x'), SE('Cries/WEAVILE'), MV(WEA_W, ['face_player', {'jump': [0, 0]}]), {'wait': 10},      # it sees you first; he takes his time
        TURN(ROM_W, 'face_player'),
        P('ROMAN', 'smug', "Took you long enough. Even the sand-crabs crossed the Brass Road faster than you."),
        N('Roman', "Your orange-jacket friend beat you to this ridge by twelve hours, by the way."),
        P('ROMAN', 'deadpan', "Marched into my six-on-six swinging like Lumen never happened. Didn't even take two of mine."),
        N('Roman', "Didn't heal, didn't speak—just bolted south toward the canyon road with smoke in his eyes."),
        CH(["Where did Reid go?", "Then stop talking and send them out."],
           [[P('ROMAN', 'neutral', "South toward Mirefen, probably. Chasing something he can punch until his pride stops aching."),
             N('Roman', "Relax—I didn't hurt his team. I just refused to pretend enthusiasm beats math.")],
            [P('ROMAN', 'smug', "Ha. Now THAT'S an attitude I can actually respect. Saves us both five minutes of sermon.")]],
           cancel=0),
        MV(WEA_W, ['through_on', 'down', 'left', 'turn_down']), SE('Cries/WEAVILE'),
        P('ROMAN', 'smug', "Let's see if you're made of sturdier brick than he is, \\PN. Full six. No excuses."),
        IF('setBattleRule("field", :DESERT); setBattleRule("canLose"); TrainerBattle.start(:RIVAL_ROMAN, "Roman", 1)',
           win, lose),
        MV(WEA_W, ['through_on', {'speed': 4}, 'right', 'down 6', {'opacity': 0}], wait=False), MV(ROM_W, ['through_on', 'right', 'down 7', {'opacity': 0}]),       # past you, back the way you came
        SETV(1),
    ])]
    # He stands in the middle of the road (53 to 57 on the map as it's drawn now).  Most people walk into the line in front of him; whoever goes round him
    # through the grass meets the second one where the cliffs close in, and gets called back, round the side he isn't on
    BACK_TO_HIM = S('px, py, r = $game_player.x, $game_player.y, []\n'
                    'side = (px >= 56) ? 57 : 54\n'
                    '(px - side).abs.times { r.push((px > side) ? PBMoveRoute::LEFT : PBMoveRoute::RIGHT) }\n'
                    '(5 - py).abs.times { r.push(PBMoveRoute::DOWN) }\n'
                    '(side - 55).abs.times { r.push((side > 55) ? PBMoveRoute::LEFT : PBMoveRoute::RIGHT) }\n'
                    'pbMoveRoute($game_player, r + [PBMoveRoute::TURN_UP])')
    t = strips('RB Roman wall', [(x, 5) for x in range(51, 60)], CH5, scene) + \
        strips('RB Roman wall behind', [(x, 2) for x in range(50, 58)], CH5, [IF('$game_variables[154] == 0', [BACK_TO_HIM, {'waitmove': True}])] + scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev('RB Roman', (55, 3), page([], 'ROMAN', 'down'), page(scene, 'ROMAN', 'down', cond=CH5), page(HIDE, cond=AT(1))),
        ev('RB Roman Weavile', (56, 3), page([], 'Followers/WEAVILE', 'down'),
           page([SE('Cries/WEAVILE')], 'Followers/WEAVILE', 'down', cond=CH5), page(HIDE, cond=AT(1))),
    ] + t


# ---- 207: Elector's Palace Mural Gallery — Dr. Solis & Tessa at Mural III (Scene 5.2) ------------------------------
SOL_G, TES_G, TAG_G = 'RB Dr. Solis', 'RB Tessa (Mural)', 'RB Archive tag (Mural)'


def mural_gallery():
    scene = [IF('$game_variables[154] == 1', [
        *WALK(25, 7, 'up', first='x'), SE('Player bump'), MV(TES_G, ['right', {'jump': [0, 0]}]), {'wait': 6},                    # Solis doesn't look round yet
        P('TESSA', 'shocked', "Hold it right there! Those brass calipers—that's the Directorate's crest!"),
        SE('GUI storage put down'), {'wait': 8}, TURN(SOL_G, 'down'),
        P('SOLIS', 'neutral', "Sharp eyes. Dr. Solis, Ecological Directorate—Field Archivist."),
        N('Dr. Solis', "And you two must be the persistent pair from Lumen's concourse."),
        P('SOLIS', 'happy', "Breathe, Miss Tessa. I am taking charcoal rubbings of sandstone, not prying it off the wall."),
        N('Dr. Solis', "Since you ran all the way up the stairs, do at least look at Mural Three."),
        TURN(SOL_G, 'up'), TURN(TES_G, 'up'), {'wait': 16},
        P('SOLIS', 'neutral', "Eighteen facets—seventeen elemental Plates ringed around one blank keystone. The Jewel of Life."),
        TURN(TES_G, 'right'),
        P('TESSA', 'angry', "Save the museum tour! Your people stole Lumen's Zap Plate and left half a million citizens in the dark!"),
        TURN(SOL_G, 'down'),
        P('SOLIS', 'neutral', "We stabilized a dangerously overloaded municipal drain, child. There is a meaningful difference."),
        N('Dr. Solis', "A leaking dam rarely writes a thank-you letter to the engineer who pulls the sluice."),
        P('TESSA', 'deadpan', "Funny—engineers usually tell the town before they pocket the dam and sell them lamps the next morning."),
        P('SOLIS', 'happy', "Touché. You really should consider archival law after the Festival, Miss Tessa."),
        SE('GUI storage pick up'), MV(SOL_G, ['through_on', 'right', 'turn_down']),
        P('SOLIS', 'neutral', "When Warden Sahar finishes testing your footing, tell her the canyon strata are already slipping."),
        MV(TAG_G, [{'opacity': 255}]), MV(SOL_G, ['down', 'right 5', {'opacity': 0}]), TURN(TES_G, 'face_player'), MV(TES_G, [{'jump': [0, 0]}]),
        P('TESSA', 'angry', "Unbelievable! She talks about robbing a city like she's shelving dusty notebooks!"),
        {'wait': 8}, TURN(TES_G, 'right'), BUBBLE(TES_G, 3), {'wait': 14},
        P('TESSA', 'shocked', "...Wait a second. \\PN—look by the base of the plinth. She dropped a red-wax archive tag!"),
        MV(TES_G, ['through_on', 'right', 'up']), SE('GUI storage pick up'), GONE(TAG_G), {'wait': 8}, TURN(TES_G, 'down'),
        N('Tessa', '"DIRECTORATE FIELD SURVEY — OSSUARY OF DUNES."'),
        P('TESSA', 'serious', "Look at the date stamp, \\PN. SIX MONTHS BEFORE LUMEN'S BLACKOUT."),
        N('Tessa', "Orin didn't improvise that relief airship—they've been charting every Plate since last autumn!"),
        P('TESSA', 'angry', "Beat Warden Sahar first so we earn her dig seal—then we're marching straight into that Ossuary!"),
        SETV(2),
    ])]
    t = strips('RB Mural III trigger', [(x, 6) for x in (24, 25, 26)], AT(1), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev('RB Dr. Solis', (25, 5), page([]), page(scene, 'SOLIS', 'up', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Tessa (Mural)', (23, 6), page([]), page(scene, 'TESSA', 'right', cond=AT(1)), page(HIDE, cond=AT(2))),
        extra(TAG_G[3:], (25, 5), 'pf_letter_flutter', 'down', AT(1), AT(2)),
    ] + t


# ---- 200: Duneholt — Soft gate note before Mural III ---------------------------------------------------------------
def duneholt():
    note = [
        N("Sahar's Aide", "Easy, challenger! Warden Sahar's still sorting Mural Gallery reports inside the Elector's Palace."),
        N("Sahar's Aide", "She said if a trainer with Lumen dust on their boots turns up, send 'em to Tessa in the Gallery first."),
        N("Sahar's Aide", "Sand waits for nobody—check the Mural Gallery, and the Dig opens right after!"),
        BACK,
    ]
    return [
        ev('RB Gym 5 gate', (8, 39),
           page(note, cond=CH5, trigger='touch', through=True),
           page([], cond=AT(2), through=True)),
    ]


# ---- 625: Ossuary of Dunes Script Vault — Unown Frieze & Solis's Proof (Scene 5.3) ---------------------------------
SOL_V, TES_V, FOLIO, UNOWN = 'RB Dr. Solis (Vault)', 'RB Tessa (Vault)', 'RB Survey folio (Vault)', ['RB Unown %d (Vault)' % i for i in (1, 2, 3, 4)]


def script_vault():
    scene = [IF('$game_variables[154] == 3', [
        *WALK(16, 12, 'up', first='x'), MV(TES_V, [{'speed': 5}, 'up', {'jump': [0, 0]}, 'turn_up']),
        P('TESSA', 'angry', "Nowhere left to smooth-talk, Dr. Solis! Six-month-old Directorate seals—right under Sahar's dunes!"),
        N('Tessa', "You've been mapping every buried Plate in Velmora since before the Festival even opened!"),
        P('SOLIS', 'neutral', "Correct. And if you quiet your pulse for five seconds, listen to the Unown around this frieze."),
        TURN(SOL_V, 'up'), TURN(TES_V, 'up'), {'wait': 14}, SE('Cries/UNOWN'), *[MV(n, ['through_on', 'wait %d' % (5 * i), {'opacity': 90}, 'wait 3', {'opacity': 200}, {'jump': [0, 0]}], wait=False) for i, n in enumerate(UNOWN)],
        {'waitmove': True}, {'wait': 20},
        N('Dr. Solis', "They are not greeting us, Miss Tessa. They are mourning a cracked foundation."),
        SE('Anim/Earth1'), SHAKE(3, 6, 26), {'wait': 14}, TURN(SOL_V, 'down'),
        P('SOLIS', 'serious', "Velmora's seventeen buried Plates are fracturing faster than any proud Warden cares to admit."),
        N('Dr. Solis', "Leave them scattered under seven quarrelling towns, and the sea-caves, dunes, and glaciers fail in a decade."),
        P('SOLIS', 'neutral', "Rebind the Jewel at Crownhaven's Crucible, and Velmora endures—even if every Warden curses our name."),
        MV(TES_V, [{'jump': [0, 0]}]),
        P('TESSA', 'angry', "Don't feed me that bullshit! You can't gut seven living kingdoms and call it rescue!"),
        P('TESSA', 'angry', "If a glacier cracks or a marsh poisons tomorrow, do you just write the town off as a rounding error?!"),
        P('SOLIS', 'serious', "If we do nothing, all seven fall together—and nobody remains to grade our manners."),
        SE('GUI storage put down'), MV(FOLIO, [{'opacity': 255}]), MV(SOL_V, ['through_on', 'right', 'turn_down']),
        P('SOLIS', 'neutral', "Walk the Leach Road south toward Mirefen, children. The blackout runoff is already poisoning the fen."),
        N('Dr. Solis', "Measure the water yourself. Then tell me the old ward-lines are still holding."),
        SE('Anim/Teleport'), FLASH(230, 230, 255, 170, 10), GONE(SOL_V), *[GONE(n, wait=False) for n in UNOWN], {'wait': 14},
        P('TESSA', 'shocked', "...She left her survey folio right on the stone! No—she didn't drop it."),
        MV(TES_V, ['through_on', 'up', 'turn_right']), {'wait': 8}, MV(TES_V, ['right', 'turn_up']), SE('GUI storage pick up'), GONE(FOLIO), TURN(TES_V, 'down'),
        P('TESSA', 'serious', "She WANTED us to read the coordinates. That's what scares me, \\PN—she actually believes her own math."),
        N('Tessa', "If anyone in Velmora can catch a half-truth buried in soil readings, it's Juno."),
        P('TESSA', 'neutral', "She's sampling runoff on Wormwood Lea south of here. Let's bring this straight to Mirefen!"),
        SETV(4),
        {'var': ['STORY_CHAPTER', 6]},
    ])]
    t = strips('RB Script Vault trigger', [(x, 12) for x in range(15, 19)], AT(3), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(4), through=True))
    return [
        ev('RB Dr. Solis (Vault)', (16, 10), page([]), page(scene, 'SOLIS', 'down', cond=AT(3)), page(HIDE, cond=AT(4))),
        ev('RB Tessa (Vault)', (15, 13), page([]), page(scene, 'TESSA', 'up', cond=AT(3)), page(HIDE, cond=AT(4))),
        extra(FOLIO[3:], (16, 10), 'pf_letter_flutter', 'down', AT(3), AT(4)),
        # they hang over the frieze, two on each side of her. Read them (nobody in the scene does)
        *[extra(n[3:], at, 'Followers/UNOWN_%d' % (ord(c) - 65), 'down', AT(3), AT(4), step=True) for n, at, c in zip(UNOWN, ((14, 9), (15, 9), (17, 9), (18, 9)), 'HOME')],
    ] + t


# ---- 606: Temple of the Noon Sun — Travelling Octave #2 (Espeon Specialist) ----------------------------------------
def noon_temple():
    talk = [IF('pfm?(:rb_octave2_done)',
               [N('Chorister (Noon)', "Your Sun Stone rests safely with our sixth voice. Seek the rest of the Choir, traveller!")],
               [N('Chorister (Noon)', "High sun burns away every shadow. Care to test your lead against my Espeon's noon rhythm?"),
                CH(['Accept the Noon test.', 'Another time.'],
                   [[IF('Prismfall::Reboot.wild_pair([[:ESPEON, 43, 0]], :MINDSCAPE)',
                        [N('Chorister (Noon)', "Clear as desert glass! I've banked a Sun Stone for the Choir's gift Eevee."),
                         S('Prismfall::Reboot.octave_bank(2, :SUNSTONE)'),
                         S('pfm_set(:rb_octave2_done)')],
                        [N('Chorister (Noon)', "The noon glare threw off your timing—step into the shade and try again whenever you're ready.")])],
                    []], cancel=1)])]
    return [ev('RB Octave #2 (Noon)', (8, 10), page(talk, 'trainer_OCTAVE_SINGER', 'down'))]


def main():
    SL.patch('613_sunbleach_flats.yaml', 613, sunbleach(), tag=TAG)
    SL.patch('207_electors_palace_mural_gallery.yaml', 207, mural_gallery(), tag=TAG)
    SL.patch('200_duneholt_terrace_bazaar.yaml', 200, duneholt(), tag=TAG)
    SL.patch('625_ossuary_of_dunes_script_vault.yaml', 625, script_vault(), tag=TAG)
    SL.patch('606_temple_of_the_noon_sun.yaml', 606, noon_temple(), tag=TAG)
    print('story_reboot_ch5: 613, 207, 200, 625, 606 patched cleanly')


if __name__ == '__main__':
    main()
