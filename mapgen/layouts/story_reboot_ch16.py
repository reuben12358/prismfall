"""Story reboot, Chapter 16 "Drowned Sanctuary": story/65_REBOOT_SCRIPT_CH16.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V165 RB_CH16_STEP, Cap 85, Nyx Gym 16):
  0 Underveil (420), the lantern-tier arch: Canon: Maren's welcome (happy if you struck / took the third road at
    Mirefen, angry if you ran the convoy) + deadpan joint slay vs Directorate enforcers + Nyx's break-in alarm -> 1
    Ruin: the four rivals hold the steps: double RIVAL_ROMAN 5 + RIVAL_TESSA 3, then RIVAL_REID 4 + RIVAL_MILA 2, then the Zoroark in the cathedral
    (the first win is flagged so a blackout doesn't replay it) -> the Dread Plate                       -> 2
  1 Drowned Cathedral (429), Canon: FIXER_VEX 5 on :NEW_MOON -> Vex locked up, the Dread Plate stays safe -> 2
  2 Underveil Gym 16 (433, Nyx): badge hook in 053_StoryReboot.rb                                        -> 3
  3 Underveil Gym (433): Brann forges the Mega Ring (AS_FORGE_REMEMBERS) -> the Act IV Plates ledger:
    Prismfall::Tallies.ignition? (Canon, 8+ Plates lost) -> Earned Game Over :GO_RB_CRUCIBLE_EARLY;
    else the END OF ACT IV card, STORY_ACT 5, STORY_CHAPTER 17                                           -> 4
  Travelling Octave #7 (Umbreon Specialist, Underveil 420 [28,30]) -> a Moon Stone (banked if Octave #6's
    payout hasn't happened yet, otherwise handed over directly).

No narration boxes (2026-12-23): what the script tells in brackets happens on the map. The lamps of the tier are lit (and go
out on Ruin), the auditors march in and the floor opens under them, Nyx shuts the gate, the Plate goes back under the
water, and at the end you watch the sky over Crownhaven, on the night it does nothing too.

    python3 -I layouts/story_reboot_ch16.py && python3 -I build.py 420 429 433 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch2 import spec_event
from story_reboot_ch15 import FLASH, SHAKE, SOFT, STEPS, ONLY, PUT, GONE, NOT_RUIN, IS_RUIN, T_FOLDER, walk, prop

TAG = 'reboot_ch16'
STEP = 'RB_CH16_STEP'
NAMES.update({'MAREN': 'Maren', 'NYX': 'Nyx', 'BRANN': 'Brann', 'VEX': 'Vex', 'REID': 'Reid', 'TESSA': 'Tessa',
              'MILA': 'Mila', 'ROMAN': 'Roman'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH16_STEP >= n
CH16 = {'var': ['STORY_CHAPTER', 16]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]


# ---- the view down the cavern: Graphics/Panoramas/pano_underveil_chasm, over the whole screen ---------------------------
# The lamps on the arches and the water under them, and at the far end the mouth of the cave, with the sky in it. Chapter 16
# opens on it, and at the end everybody looks at it to see what the sky over Crownhaven does. The picture sits in the map's
# own viewport, so the map's colour and the fades go over it too. $pf_view: the black behind it, the picture, the light. If
# anything goes wrong they are all taken off again, and the scene goes on without. ($game_screen: no screen, nothing drawn.)
def VIEW(ruby):
    return S('if $game_screen\n  begin\n' + '\n'.join('    ' + l for l in ruby.split('\n'))
             + '\n  rescue StandardError\n    ($pf_view || []).each { |s| s.dispose }\n    $pf_view = nil\n  end\nend')


def view(dim=0, burning=False):
    """it comes up over the map. `burning`: with the Crucible's light already standing in the sky"""
    return ([VIEW('($pf_view || []).each { |s| s.dispose }\n'
                  '$pf_view = [Sprite.new(Spriteset_Map.viewport), Sprite.new(Spriteset_Map.viewport)]\nback, pic = $pf_view\n$pf_view.each { |s| s.opacity = 0 }\n'
                  'back.bitmap = Bitmap.new(Graphics.width + 64, Graphics.height + 64)\n'
                  'back.bitmap.fill_rect(0, 0, back.bitmap.width, back.bitmap.height, Color.new(0, 0, 0))\nback.x = back.y = -32\nback.z = 8000\n'
                  'pic.bitmap = RPG::Cache.load_bitmap("Graphics/Panoramas/", "pano_underveil_chasm")\npic.z = 8001'
                  + ('\npic.tone = Tone.new(%d, %d, %d, 0)' % (dim, dim, dim) if dim else ''))]
            + ([light(grow=False)] if burning else [])
            + [VIEW('15.times { |i| $pf_view.each { |s| s.opacity = (i + 1) * 17 }; pbWait(0.04) }')])


def light(grow=True):
    """a pillar of white and gold, standing on the roofs of Crownhaven at the far end of the cave"""
    # four hard bands from the outside in, two screen pixels to one of the picture's
    return VIEW('beam = Sprite.new(Spriteset_Map.viewport)\n$pf_view.push(beam)\nbeam.bitmap = Bitmap.new(44, 114)\n'
                '[[0, 255, 150, 40, 70], [6, 255, 184, 70, 150], [12, 255, 226, 140, 230], [18, 255, 252, 236, 255]].each { |x, r, g, b, a| beam.bitmap.fill_rect(x, 0, 44 - (x * 2), 114, Color.new(r, g, b, a)) }\n'
                'beam.x, beam.y, beam.oy, beam.z = 246, 126, 114, 8002\n$pf_view[1].tone = Tone.new(-40, -44, -64, 0)'
                + ('\n12.times { |i| beam.zoom_y = (i + 1) / 12.0; pbWait(0.03) }' if grow else '\nbeam.opacity = 0'))


def light_dies():
    return VIEW('24.times { |i| $pf_view[2].opacity = (i.even? ? 235 : 150) - (i * 6); pbWait(0.05) }\n$pf_view.pop.dispose\n'
                '10.times { |i| $pf_view[1].tone = Tone.new(-36 + (i * 4), -40 + (i * 4.4), -58 + (i * 6.4), 0); pbWait(0.05) }')


def view_off(): return VIEW('15.times { |i| $pf_view.each { |s| s.opacity = 255 - ((i + 1) * 17) }; pbWait(0.04) }\n$pf_view.each { |s| s.dispose }\n$pf_view = nil')


# ---- 420: Underveil — Maren's welcome & Nyx's shelter / the Ruin gauntlet (Scene 16.1) ------------------------------
MAREN, NYX, AT_PILLAR = 'RB Maren (Lantern tiers)', 'RB Nyx (Lantern tiers)', {'ROMAN': 'RB Roman (Lantern tiers)', 'TESSA': 'RB Tessa (Lantern tiers)'}
ENFORCER, AUDITOR, WARRANT = 'RB Ledger Enforcer', 'RB Junior Auditor', 'RB Triple-stamped warrant'
LIDS, PITS = ('RB Trapdoor lid 1', 'RB Trapdoor lid 2'), ('RB Trapdoor 1', 'RB Trapdoor 2')
ARCH = {who: 'RB %s (Arch)' % who.title() for who in ('ROMAN', 'REID', 'TESSA', 'MILA')}
DOWN = {who: 'RB %s (Arch, down)' % who.title() for who in ('ROMAN', 'TESSA')}
DREAD = 'RB Dread Plate (Underveil)'
# the lamps of the tier, on the balustrade and along the foot of Nyx's Hall: nobody can walk on any of these tiles
LANTERNS = [(14, 21), (17, 21), (20, 21), (23, 21), (16, 16), (18, 16), (24, 16), (26, 16), (11, 21), (8, 21), (31, 21)]
CH17 = {'var': ['STORY_CHAPTER', 17]}


def lantern(i, at):
    """whatever lives in Nadir's lamps glows blue-green, and breathes. Each keeps its own time. On Ruin they go out, and stay out"""
    lit = page([], 'pf_road_lantern_lit', cond=CH16, through=True)
    a, b = 7 + i * 3 % 5, 5 + i * 2 % 4
    lit.update(move='custom', freq=6, route=[{'graphic': ['pf_road_lantern_lit', 140, 2, 0]}, {'opacity': 255}, 'wait %d' % a, {'opacity': 220}, 'wait %d' % b,
                                             {'opacity': 245}, 'wait %d' % b, {'opacity': 195}, 'wait %d' % a])
    return ev('RB Lantern %d' % (i + 1), at, page([]), lit, page([], 'pf_road_lantern_off', cond=dict(CH16, self='A'), through=True), page(HIDE, cond=CH17))


def goes_out(i):
    return [S('$game_self_switches[[420, %%EV[RB Lantern %d]%%, "A"]] = true\n$game_map.need_refresh = true' % (i + 1)), SOFT('PC close', 45, 80), {'wait': 5}]


def underveil():
    trap = [
        SE('Switch'),
        # the floor they were standing on isn't there. They are, one tile back, and the warrant isn't
        *[PUT(n, 21 + i, 19) for i, n in enumerate(PITS)],
        *[MV(n, [{'opacity': 0}], wait=False) for n in LIDS], *[MV(n, [{'opacity': 255}], wait=False) for n in PITS], SHAKE(3, 9, 8),
        MV(ENFORCER, ['dir_fix_on', {'jump': [0, 1]}, 'dir_fix_off'], wait=False), MV(AUDITOR, ['dir_fix_on', {'jump': [0, 1]}, 'dir_fix_off'], wait=False),
        MV(WARRANT, ['down', 'wait 2', {'opacity': 130}, 'wait 2', {'opacity': 0}]), {'wait': 10}, SOFT('Anim/Water1', 50), {'wait': 10},
    ]
    shut = [{'wait': 10}, SOFT('Switch', 60, 90), *[MV(n, [{'opacity': 0}], wait=False) for n in PITS], *[MV(n, [{'opacity': 255}], wait=False) for n in LIDS], {'wait': 8}]
    run = [MV(ENFORCER, [{'speed': 5}] + ['left'] * 10 + [{'opacity': 0}], wait=False), MV(AUDITOR, [{'speed': 5}] + ['left'] * 10 + [{'opacity': 0}], wait=False)] + shut

    def glance(who):
        """one slow, deeply unbothered look, pillar to pillar"""
        return [MV(NYX, ['wait 8', 'turn_left'], wait=False), MV(AT_PILLAR[who], ['turn_right', 'wait 8']), {'wait': 8},
                *[S('pf_emote("%s", :dots) rescue nil' % n) for n in (NYX, AT_PILLAR[who])], {'wait': 26}]

    def off(who): return MV(AT_PILLAR[who], ['down'] * (1 if who == 'ROMAN' else 2) + ['left'] * 7 + [{'opacity': 0}], wait=False)
    puzzled = MV(ENFORCER, ['turn_down', 'wait 3', 'turn_left', 'wait 3', 'turn_right', 'wait 3', 'turn_up'], wait=False)
    slay_roman = glance('ROMAN') + [
        P('NYX', 'deadpan', "Triple-stamped. How terrifying. Tell me, darling—did Crownhaven forget to mention your wax seal is upside down?"),
        P('ROMAN', 'deadpan', "And signed by a clerk who transferred to Ossaria three weeks ago. Also, you're both standing on a trapdoor."),
        puzzled,
        N('Ledger Enforcer', "W-what?! That warrant was verified by—wait, what trapdoor—?!"),
        *trap,
        P('NYX', 'smug', "The one over the brackish canal, sweetheart. Though if you prefer the stairs, they're right behind your ego."),
        P('ROMAN', 'smug', "I'll count to three. One. Two—"),
        SE('Door exit'),
        N('Junior Auditor', "RETREAT! THE STATUTE DOESN'T COVER CANALS! BACK TO THE LIFT!"),
        *run,
        P('NYX', 'happy', "Honestly, Roman, we should charge admission. Shame you didn't visit Nadir sooner."),
        P('ROMAN', 'deadpan', "Don't get sentimental, Nyx. Your canal smells terrible."),
        off('ROMAN'),
    ]
    slay_tessa = glance('TESSA') + [
        P('NYX', 'deadpan', "Triple-stamped. How terrifying. Tell me, darling—did Crownhaven forget to mention your wax seal is upside down?"),
        P('TESSA', 'deadpan', "And Section Twelve expired Tuesday. That's a Mirefen dock-stamp, not a warrant—I photographed the real one."),
        puzzled,
        N('Ledger Enforcer', "W-what?! Impossible—who even are you two—?!"),
        *trap,
        P('NYX', 'smug', "The Warden whose trapdoor you're standing on, sweetheart. And the girl holding the receipts."),
        P('TESSA', 'smug', "The brackish canal's twenty feet straight down, by the way. Lovely swim this time of night."),
        SE('Door exit'),
        N('Junior Auditor', "RETREAT! THE STATUTE DOESN'T COVER CANALS! BACK TO THE LIFT!"),
        *run,
        P('NYX', 'happy', "Honestly, Tessa, we should charge admission. Crisp footwork with that counterfeit stamp."),
        P('TESSA', 'neutral', "Wasn't even hard. Orin's auditors never read their own footnotes."),
        off('TESSA'),
    ]
    canon = walk('left', ('x', 21), ('y', 17)) + [
        # first, where you are: the lamps, the arches, and the water going down into the dark
        SOFT('Anim/Saint6', 45), *view(), {'wait': 44}, view_off(), {'wait': 4},
        # Maren comes off the wall to say hello, and doesn't get to
        MV(MAREN, ['down', 'turn_right']), {'wait': 10},
        MV(ENFORCER, [{'opacity': 255}] + ['right'] * 9 + ['up'], wait=False), MV(AUDITOR, ['wait 5', {'opacity': 255}] + ['right'] * 11 + ['up'], wait=False),
        *STEPS(3, 5, 50, 90), MV('player', ['turn_down'], wait=False), MV(MAREN, ['wait 3', 'turn_down']), *STEPS(3, 5, 50, 90), {'waitmove': True},
        SE('GUI pokedex open'), PUT(WARRANT, 21, 18), MV(WARRANT, [{'opacity': 255}]), {'wait': 6},      # held up in front of him, at arm's length
        N('Ledger Enforcer', "Halt! By Emergency Mandate Section Twelve, Underveil's shadow-markets and lanterns are hereby impounded!"),
        MV(AUDITOR, [{'jump': [0, 0]}], wait=False),
        N('Junior Auditor', "Step aside, locals! We have *triple-stamped* Directorate ink and a very strict timetable!"),
        IF('pf_chose?(:ch15_roman_deal, :clean)', slay_roman, slay_tessa),
        MV(MAREN, ['turn_right'], wait=False), MV('player', ['turn_left'], wait=False), {'wait': 8},
        IF('pf_chose?(:ch6_mirefen_strike, :strike) || pf_chose?(:ch6_mirefen_strike, :third_road)',
           [P('MAREN', 'happy', "Hah! Look who dropped down the Hanging Stair! Welcome to Nadir's safe-house, \\PN."),
            N('Maren', "You stood by Mirefen when it counted—beds, hot soup, and dry boots are on the house!")],
           [P('MAREN', 'angry', "Only reason I'm letting a Crownhaven lapdog past my lanterns is Nyx vouched for you."),
            N('Maren', "Mirefen remembers who signed our lifts over to Zenith. Keep your hands where I can see 'em.")]),
        MV(NYX, ['up', 'up', 'left']), MV('player', ['turn_right']),
        P('NYX', 'neutral', "Save the nostalgia for after midnight, darling—we have an actual pest problem at the Drowned Cathedral."),
        P('NYX', 'angry', "Vex severed ties with Orin's Directorate an hour ago. Turns out even rats can smell a sinking airship."),
        P('NYX', 'serious', "He's cracking our sunken vault for the Dread Plate to buy his own passage across the outer sea."),
        N('Nyx', "Head east to the Drowned Cathedral, \\PN. I'll lock the south arch—let's end his little tour tonight."),
        # and they go on ahead of you
        MV(NYX, ['right'] * 8 + [{'opacity': 0}], wait=False), MV(MAREN, ['down'] + ['right'] * 10 + [{'opacity': 0}]),
        SETV(1),
    ]
    ruin = [
        IF('$game_player.y != 19', walk('up', ('y', 18), ('x', 21), ('y', 19))),
        IF('!pfm?(:rb_ch16_ruin_g1)', [
            SOFT('Anim/Saint6', 45, 70), *view(dim=-24), {'wait': 30}, view_off(), {'wait': 8},
            # all four of them across the arch, and Roman walks out in front of the other three
            MV(ARCH['ROMAN'], ['down', 'left', 'left', 'turn_down']), {'wait': 8},
            P('ROMAN', 'serious', "Hold the line behind me, all three of you. If \\PN wants the Dread Plate, they're carving through us first."),
            P('REID', 'sad', "\\PN... please. One last time—stop before there's nothing left of who we were on that ferry!"),
            MV(ARCH['TESSA'], ['turn_right']),
            P('TESSA', 'angry', "Save your breath, Reid! Look at their eyes—they don't give a fuck who we were anymore!"),
            MV(ARCH['TESSA'], ['turn_down']),
            P('ROMAN', 'deadpan', "Funny. I spent six months calling you soft, \\PN. Turns out you were just cheap."),
            MV(ARCH['TESSA'], ['down', 'turn_down']),
            P('TESSA', 'angry', "Step aside, Roman. I'm taking the first turn."),
            P('ROMAN', 'serious', "No. We finish this together, then I never say that name again."),
            IF('setBattleRule("field", :NEW_MOON); TrainerBattle.start(:RIVAL_ROMAN, "Roman", 5, :RIVAL_TESSA, "Tessa", 3)',
               [S('pfm_set(:rb_ch16_ruin_g1)'), S('$player.heal_party'),
                # when the light comes back they are where it put them, one at the foot of each pillar (the (Arch, down) events)
                S('$game_map.need_refresh = true'), SE('Anim/Crash'), FLASH(255, 255, 255, 255, 12), SHAKE(6, 9, 16), {'wait': 20}]),
        ]),
        IF('pfm?(:rb_ch16_ruin_g1)', [
            MV(ARCH['REID'], ['down', 'turn_down'], wait=False), MV(ARCH['MILA'], ['down', 'turn_down']),
            P('REID', 'sad', "Ferrow's pier, \\PN. I practised that speech for you in the mirror for twenty minutes."),
            MV(ARCH['MILA'], ['turn_left']),
            P('MILA', 'serious', "Reid, stop. Look at their face. They're not even listening."),
            P('REID', 'sad', "Yeah... Shit. I really thought you were my best friend, \\PN."),
            MV(ARCH['MILA'], ['down', 'turn_down']),
            P('MILA', 'angry', "Stay behind me, Reid. No more favors."),
            IF('setBattleRule("field", :NEW_MOON); TrainerBattle.start(:RIVAL_REID, "Reid", 4, :RIVAL_MILA, "Mila", 2)', [
                SE('Anim/Crash'), FLASH(255, 255, 255, 255, 12), SHAKE(6, 9, 16),
                MV(ARCH['REID'], ['through_on', 'dir_fix_on', {'jump': [-1, -2]}, 'dir_fix_off', 'wait 4', 'turn_up'], wait=False),
                MV(ARCH['MILA'], ['through_on', 'dir_fix_on', {'jump': [0, -2]}, 'dir_fix_off', 'wait 4', 'turn_up']), {'wait': 20},
                MV(DOWN['ROMAN'], ['turn_right']),
                P('ROMAN', 'angry', "...Get up, Reid... get back to Crownhaven... warn Harlan and Orin..."),
                MV(DOWN['ROMAN'], ['turn_down']),
                # nobody says anything after that. You walk in between them, and the lamps go out behind you
                S('pbBGMFade(1.5) rescue nil'), {'tone': [-74, -68, -26, 40, 60]}, {'wait': 24},
                MV('player', ['up', 'up', 'turn_right', 'wait 10'] + ['right'] * 6, wait=False),
                *goes_out(0), *goes_out(4), *goes_out(1), *goes_out(5), *goes_out(2), *goes_out(6), *goes_out(3), *goes_out(7), {'waitmove': True},
                *goes_out(8), *goes_out(9), *goes_out(10),
            ] + BLACK + [
                # the cathedral, in the dark: a door, water, and something purple coming up out of it
                SE('Door enter'), {'wait': 16}, SOFT('Anim/Water2', 60), {'wait': 18}, SOFT('Anim/Water2', 60, 80), {'wait': 24},
                # what lives on it (Bosses 137). Losing to it is a game over, so there is no way back up the steps without the Plate
                S('$player.heal_party'), IF('Prismfall::Bosses.wild_battle(:ZOROARK_CATHEDRAL)', [
                    {'wait': 20}, SE('Anim/Saint9'), FLASH(150, 70, 225, 220, 34), {'wait': 36},
                    SETV(2), MV('player', ['turn_down'], wait=False), MV(DREAD, [{'opacity': 255}]),
                ] + FADEIN + [
                    {'wait': 26}, SOFT('Anim/Darkness2', 50), MV(DREAD, ['dir_fix_on', 'down', {'opacity': 0}]), SE('GUI storage put down'),
                    S('$game_map.autoplay rescue nil'),
                ]),
            ]),
        ]),
    ]
    scene = [IF('$game_variables[165] == 0', [IF(RUIN, ruin, canon)])]
    t = strips('RB Lantern-tier arch', [(x, 18) for x in (20, 21, 22, 23)], CH16, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))

    octave = [IF('pfm?(:rb_octave7_done)',
                 [N('Octave Singer (Moon)', "Seven voices sung beneath the stone. Only the final Octave remains—where the Gloamwood thins.")],
                 [N('Octave Singer (Moon)', "Down here beneath the cliffs, the moon never rises—yet Umbreon's rings still keep perfect time."),
                  N('Octave Singer (Moon)', "Can your squad match our seventh chord in the dark?"),
                  CH(['Accept the Moon test.', 'Not yet.'],
                     [[IF('Prismfall::Reboot.wild_pair([[:UMBREON, 84, 0]], :NEW_MOON)',
                          [N('Octave Singer (Moon)', "A luminous, moonlit tempo! The Octave's seventh voice owes you its Moon Stone."),
                           S('PrismfallMaps.flags[:octave_eevee_awarded] ? pbReceiveItem(:MOONSTONE) : Prismfall::Reboot.octave_bank(7, :MOONSTONE)'),
                           IF('!PrismfallMaps.flags[:octave_eevee_awarded]',
                              [N('Octave Singer (Moon)', "I've banked it with the Frost singer in Gravenmoor. Finish the sixth voice and it's yours.")]),
                           S('pfm_set(:rb_octave7_done)')],
                          [N('Octave Singer (Moon)', "The shadows outlasted your cadence. Rest beneath the lanterns and try again.")])],
                      [N('Octave Singer (Moon)', "The dark is patient. Return when you wish to sing.")]], cancel=1)])]

    def somebody(name, at, sprite, d, only): return ev(name, at, page([]), page(ONLY(only, scene), sprite, d, cond=CH16), page(HIDE, cond=AT(1)))
    def thing(name, at, sprite, **kw): return prop(name[3:], at, CH16, AT(1), sprite, **kw)
    clean = 'choice(:ch15_roman_deal) == :clean'
    return [
        somebody(MAREN, (20, 16), 'MAREN', 'down', NOT_RUIN),
        somebody(NYX, (23, 19), 'NYX', 'down', NOT_RUIN),                  # against the east pillar of the landing; whoever came down with you has the west one
        ev('RB Octave #7 (Moon)', (28, 30), page([]), page(octave, 'trainer_OCTAVE_SINGER', 'down', cond=CH16)),
    ] + t + [
        somebody(AT_PILLAR['ROMAN'], (19, 19), 'ROMAN', 'down', clean + ' && ' + NOT_RUIN),
        somebody(AT_PILLAR['TESSA'], (19, 18), 'TESSA', 'down', '!(' + clean + ') && ' + NOT_RUIN),
        thing(ENFORCER, (12, 20), 'trainer_MERIDIAN_DIRECTORATE', d='right', opacity=0), thing(AUDITOR, (11, 20), 'trainer_MERIDIAN_AGENT_F', d='right', opacity=0),
        *[prop(n[3:], (21 + i, 19), CH16, CH17, 'pf_road_pit_filled') for i, n in enumerate(LIDS)], *[thing(n, (21 + i, 20), 'pf_road_pit', opacity=0) for i, n in enumerate(PITS)],
        thing(WARRANT, (20, 20), 'pf_letter_flutter', opacity=0, step=True),
        somebody(ARCH['TESSA'], (20, 17), 'TESSA', 'down', IS_RUIN + ' && !map_flag(:rb_ch16_ruin_g1)'), somebody(ARCH['REID'], (21, 17), 'REID', 'down', IS_RUIN),
        somebody(ARCH['MILA'], (22, 17), 'MILA', 'down', IS_RUIN), somebody(ARCH['ROMAN'], (23, 17), 'ROMAN', 'down', IS_RUIN + ' && !map_flag(:rb_ch16_ruin_g1)'),
        thing(DOWN['ROMAN'], (18, 20), 'ROMAN', d='up', only=IS_RUIN + ' && map_flag(:rb_ch16_ruin_g1)'),
        thing(DOWN['TESSA'], (24, 20), 'TESSA', d='up', only=IS_RUIN + ' && map_flag(:rb_ch16_ruin_g1)'),
        prop(DREAD[3:], (27, 16), CH16, AT(3), 'pf_mirror_plate', d='up', opacity=0),
    ] + [lantern(i, at) for i, at in enumerate(LANTERNS)]


# ---- 429: Drowned Cathedral of Aurel — Vex's rogue final stand (Scene 16.2) -----------------------------------------
VEX, NAVE_NYX, NAVE_MAREN, SIPHON, ALTAR_PLATE, LEAF = ('RB Vex (Altar)', 'RB Nyx (Cathedral)', 'RB Maren (Cathedral)', 'RB Siphon box', 'RB Dread Plate (Altar)',
                                                        'RB South gate (middle)')
RIPPLES = [(12, 14), (22, 15), (11, 17), (23, 18)]              # on the pools: the box is pulling on all of it


def drowned_cathedral():
    scene = [IF('$game_variables[165] == 1 && !' + RUIN, [
        IF('$game_player.y == 13', walk('down', ('x', 18)))] + walk('up', ('y', 16), ('x', 17)) + [
        # he's bent over the box and hasn't heard you. Then the only way out shuts, a long way behind you
        SE('Anim/Paralyze1'), MV(SIPHON, [{'jump': [0, 0]}]), {'wait': 8}, SE('Anim/Paralyze1'), {'wait': 6},
        S('pbScrollMapTo(17, 26, 5)'), MV(NAVE_NYX, ['left', 'turn_down', 'wait 5']),
        SE('Anim/Crash'), MV(LEAF, [{'opacity': 255}]), SHAKE(4, 9, 12), {'wait': 10}, MV(NAVE_NYX, ['turn_up', 'wait 6']),
        MV(NAVE_NYX, ['right', {'speed': 4}] + ['up'] * 13, wait=False),
        S('pbScrollMapToPlayer(5)'), MV(VEX, [{'jump': [0, 0]}, 'turn_right', 'wait 2', 'turn_down']),
        P('VEX', 'angry', "Back off! I know how Orin's shit ends, and no street fixer gets a chair at that table!"),
        P('VEX', 'smug', "Once that Crucible fires, guys like me get swept under the rug. One Dread Plate buys me a boat off this continent!"),
        P('NYX', 'deadpan', "Orin froze your accounts at six, darling. You're robbing my cellar on credit."),
        P('VEX', 'smug', "Correction. I'm taking severance pay in high-grade crystal."),
        P('NYX', 'deadpan', "All those basements you've slithered through, Vex. Funny how they all end in mine."),
        P('NYX', 'serious', "You ran out of tunnels—and out of buyers. Take him down, \\PN."),
        IF('setBattleRule("field", :NEW_MOON); TrainerBattle.start(:FIXER_VEX, "Vex", 5)', [
            SE('Anim/Paralyze3'), MV(SIPHON, ['step_anime_off', {'jump': [0, 0]}], wait=False), MV(VEX, ['turn_left', 'wait 3', 'turn_right', 'wait 3', 'turn_down']),
            P('VEX', 'panic', "No—no, my whole squad's out! Hey, wait—easy! Don't throw me in Nyx's lockup, I'll talk!"),
            P('NYX', 'smug', "Dry cell, cold porridge, zero windows—consider it a lovely sabbatical until the Equinox passes."),
            P('NYX', 'happy', "Maren, collect the trash. Velmora's done tripping over Vex's errands."),
            MV(NAVE_MAREN, [{'opacity': 255}, {'speed': 4}] + ['up'] * 9 + ['left']), MV(VEX, [{'jump': [0, 0]}, 'turn_right']), {'wait': 6},
        ] + BLACK + [
            MV('RB Vex (Altar)', [{'opacity': 0}]), MV(NAVE_MAREN, [{'opacity': 0}]), MV(SIPHON, [{'opacity': 0}]), SE('Door close'), {'wait': 16},
        ] + FADEIN + [
            # the Plate is still lying there. It goes under by itself
            {'wait': 8}, SE('Anim/Water3'), MV(ALTAR_PLATE, [{'opacity': 170}, 'wait 6', {'opacity': 110}, 'wait 6', {'opacity': 50}, 'wait 6', {'opacity': 0}]), {'wait': 12},
            P('NYX', 'neutral', "There. Back to bed, darling."),
            MV(NAVE_NYX, ['turn_left']), MV('player', ['turn_right']),
            P('NYX', 'happy', "Clean finish, \\PN. Step into Underveil Gym for Badge Sixteen—fair warning, I fight Doubles and never play nice."),
            P('NYX', 'neutral', "Oh—and Warden Brann hauled half an anvil down the Hanging Stair just to wait by my doors for you."),
            MV(NAVE_NYX, ['down'] * 7 + [{'opacity': 0}]),
            SETV(2),
        ]),
    ])]
    t = strips('RB Sunken nave', [(x, 16) for x in (15, 16, 17, 18)], AT(1), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))

    def solid(name, at, sprite, d='down', **kw): return ev(name, at, page([]), page([], sprite, d, cond=AT(1), **kw), page(HIDE, cond=AT(2)))
    return [
        ev(VEX, (17, 14), page([]), page(scene, 'VEX', 'left', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev(NAVE_NYX, (18, 29), page([]),                                    # she let you in, and she's standing by the gate
           page([P('NYX', 'serious', "Vex is cornered up on the altar. I've got the south arch bolted—go end it.")],
                'NYX', 'left', cond=AT(1)),
           page(HIDE, cond=AT(2))),
    ] + t + [
        solid(SIPHON, (16, 14), 'pf_brass_detonator', 'left', step=True), solid(ALTAR_PLATE, (16, 13), 'pf_mirror_plate', 'up'),
        # two leaves of the gate are shut already; the middle one is how you came in, and how you'd leave
        solid('RB South gate (west)', (16, 30), 'pf_barricade_grille'), solid('RB South gate (east)', (18, 30), 'pf_barricade_grille'),
        prop(LEAF[3:], (17, 30), AT(1), AT(2), 'pf_barricade_grille', opacity=0), prop(NAVE_MAREN[3:], (19, 23), AT(1), AT(2), 'MAREN', d='up', opacity=0),
    ] + [prop('Pool ripple %d' % (i + 1), at, AT(1), AT(2), 'pf_hush_ripple', d='left', step=True) for i, at in enumerate(RIPPLES)]


# ---- 433: Underveil Gym — Brann's Mega Ring & the end-of-Act-IV Plates ledger ---------------------------------------
# The night after it goes one of three ways, and for all three you're looking the same way: down the cave, at the sky over
# Crownhaven. story_zzz_who_you_become.py puts the middle one in (it lights, and goes out), made of these same pieces.
BRANN, IRON_BOX, RING = 'RB Brann (Underveil Gym)', 'RB Iron box', 'RB Mega Ring'
UP_FRONT = '$game_player.y < 12'                                # still up by Nyx, not just walked in through the doors


def look_up():
    """a tremor, the lamps dip, and everybody stops and looks"""
    dip = [{'tone': [-60, -58, -10, 20, 3]}, {'wait': 5}, {'tone': [0, 0, 0, 0, 3]}, {'wait': 6}]
    return [SOFT('Anim/Earth5', 70, 80), SHAKE(2, 6, 24)] + dip + dip + [MV(BRANN, ['turn_up'], wait=False), MV('player', ['turn_up']), {'wait': 10}] + view()


def lit():
    """the Crucible catches: the lamps die, and something stands up in the sky"""
    return [{'wait': 16}, SE('Anim/HyperBeam'), light(), FLASH(255, 228, 160, 235, 30), SHAKE(4, 6, 60), {'wait': 44},
            {'tone': [-104, -108, -100, 0, 10]}, {'wait': 8}, view_off()]


def burns_out():
    """the same sky again, with that thing in it, and then without it"""
    return view(burning=True) + [{'wait': 14}, light_dies(), {'wait': 20}]


def look_back(): return [view_off(), MV(BRANN, ['turn_left'], wait=False), MV('player', ['turn_right'])]


def quiet_night():
    """nothing happens to the sky, and you watch it not happen"""
    return look_up() + [
        P('BRANN', 'neutral', "That way's Crownhaven. Watch the sky."),
        {'wait': 70},
        P('BRANN', 'happy', "...Nothing. Good. He hasn't got enough of them to start the thing."),
    ] + look_back()


def underveil_gym():
    act4_end = BLACK + [
        S('pfm_card(:PF_RB_ACT4_END, "END OF ACT IV", "The Mirror Underground & The Crucible")'),
        SETV(4),
        {'var': ['STORY_ACT', 5]},
        {'var': ['STORY_CHAPTER', 17]},
    ] + FADEIN
    by_the_doors = [PUT(n, 12, 18) for n in (IRON_BOX, RING)] + walk('right', ('y', 18), ('x', 11)) + [MV(BRANN, ['turn_left'])]
    round_nyx = [IF('$game_player.y < 5', walk('down', ('x', 12)))]          # from behind her throne: not through her
    # Ruin (Claude, 2026-12-23): until now Brann gave the player who'd just taken the Dread Plate his blessing
    ruin = [
        # he comes in, and stops at the bottom of the steps
        IF(UP_FRONT, round_nyx + walk('down', ('y', 6), ('x', 11), ('y', 8)) + [
            SE('Door enter'), *STEPS(2, 5), MV(BRANN, [{'speed': 4}, 'left', 'left', 'left'] + ['up'] * 7), {'wait': 10}], by_the_doors),
        P('BRANN', 'angry', "I'd made you this before I heard."),
        # he puts it down where you'll have to come and get it, and he doesn't look round again
        IF(UP_FRONT, [PUT(IRON_BOX, 11, 10)]), MV(IRON_BOX, [{'opacity': 255}]), SE('GUI storage put down'), {'wait': 8},
        MV(BRANN, ['turn_down']),
        N('Brann', "I don't un-make things. So take it. There's Cindervault iron in the rim. You can look at that when it gets quiet."),
        IF(UP_FRONT, [MV('player', ['down'])]), {'wait': 4}, MV(IRON_BOX, [{'opacity': 0}]),
        S('pbReceiveItem(:MEGARING) if !$bag.has?(:MEGARING)'),
        P('BRANN', 'serious', "Don't come to my forge. Your name's still chalked up on the board. I'll see to that."),
        IF(UP_FRONT, [MV(BRANN, [{'speed': 3}] + ['down'] * 6 + [{'opacity': 0}]), SE('Door exit')]),
    ] + act4_end
    scene = [IF('$game_variables[165] == 3 && ' + RUIN, ruin), IF('$game_variables[165] == 3 && !' + RUIN, [
        # up at the front or down by the doors, it ends the same way: you on the left, him on the right, and the box held out between you
        IF(UP_FRONT, [PUT(RING, 11, 7)] + round_nyx + walk('right', ('y', 7), ('x', 10)) + STEPS(2, 5)
           + [MV(BRANN, [{'speed': 4}, 'left'] + ['up'] * 6 + [{'speed': 3}] + ['up'] * 5 + ['turn_left'])], by_the_doors),
        {'wait': 6}, MV(IRON_BOX, [{'opacity': 255}]), SOFT('GUI storage put down', 60, 70), {'wait': 8},
        P('BRANN', 'happy', "Sixteen badges' worth of soot, frost, and bruised knuckles. Told you in Cindervault good steel doesn't crack—it tempers."),
        SE('Anim/metal'), MV(IRON_BOX, [{'opacity': 0}], wait=False), MV(RING, [{'opacity': 255}]), SOFT('Anim/Shiny sparkle', 70), {'wait': 20},     # the lid
        P('BRANN', 'neutral', "Stayed up three nights over my own hearth-fire beating that band flat—couldn't let some Crownhaven jeweler touch it."),
        P('BRANN', 'happy', "Folded a sliver of Cindervault iron right into the rim, so you never forget which towns stood at your back."),
        P('BRANN', 'serious', "Hold out your wrist, \\PN. A Warden doesn't forge a Mega Ring for just any challenger. You earned every hammer-strike."),
        SOFT('Anim/metal', 50, 140), MV(RING, ['dir_fix_on', {'speed': 2}, 'left', {'opacity': 0}]),
        S('Prismfall::Trials.complete(:AS_FORGE_REMEMBERS, nil, false) rescue nil'),
        S('pbReceiveItem(:MEGARING) if !$bag.has?(:MEGARING)'),
        P('BRANN', 'serious', "Crownhaven's clock is running thin. Use that bond well. He won't wait for us to catch our breath."),
        IF('Prismfall::Tallies.ignition?', look_up() + lit() + [
            P('BRANN', 'shocked', "...No. Too many Plates slipped through our hands. The Crucible's already firing—we ran out of time!"),
            S('Prismfall.game_over(:GO_RB_CRUCIBLE_EARLY)'),
        ], quiet_night() + [
            P('BRANN', 'happy', "The Blind Road north to Gloaming is open, \\PN. Go finish it—every forge in Velmora's burning for you."),
        ] + act4_end),
    ])]
    here = lambda name, at, sprite, d='down', **kw: prop(name[3:], at, AT(3), AT(4), sprite, d, opacity=0, **kw)
    return [
        ev(BRANN, (13, 18), page([]),
           # Nyx says he's waiting by her doors, so he is (on Ruin she says he's outside), turning the box over in his hands
           dict(page(ONLY(NOT_RUIN, [P('BRANN', 'happy', "After. Go on. She doesn't like to be kept.")]), 'pose_BRANN', 'down', cond=AT(2), step=True), speed=1),
           page(scene, 'BRANN', 'up', cond=AT(3), trigger='autorun'),
           page(HIDE, cond=AT(4))),
        here(IRON_BOX, (11, 7), '', tile=T_FOLDER), here(RING, (12, 7), 'pf_synchro_collar_spark', step=True),
    ]


def main():
    SL.patch('420_underveil.yaml', 420, underveil(), tag=TAG)
    # the map's own archivist stands three steps from where Vex is; he isn't there while Vex is, and he's back in Chapter 17
    his = [p for p in spec_event('429_drowned_cathedral.yaml', 429, 'Cathedral Archivist')['pages'] if p.get('story') != TAG]
    SL.patch('429_drowned_cathedral.yaml', 429, drowned_cathedral(), pages={'Cathedral Archivist': [page([], cond=AT(1)), dict(his[0], cond=CH17)]}, tag=TAG)
    SL.patch('433_underveil_gym_433.yaml', 433, underveil_gym(), tag=TAG)
    print('story_reboot_ch16: 420, 429, 433 patched cleanly')


if __name__ == '__main__':
    main()
