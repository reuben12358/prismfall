"""Story reboot, Chapter 4 "Lights Out in Lumen", the end of Act I: Gemini's story/53_REBOOT_SCRIPT_CH4.md on the maps
(Claude, 2026-12-16).

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb). The old Chapters 5-6 on these maps (CH5_STEP / V125: Juno's letter, the NULL scanner, Rook's
stream in the Lowlight, the Tenth Year Gala, the Shatter, Larch at 3 a.m.) are in Prismfall::Reboot::RETIRED.

Steps (V153 RB_CH4_STEP, the script's numbers; Chapter 4 opens with Badge 3, V102 STORY_CHAPTER 4):
  0 the Lock Road into Lumen; the Circuit Gym is shut while Rook is up the Spire
  0 Harlan and Zygarde 10% backstage in the Gala Hall (186)                                 -> 1 (the gym opens)
  1 Gym 4 (193, Rook): the badge (053's badge hook)                                          -> 2
  2 the Concourse at night (180): the blackout and the split, :ch4_lumen_split              -> 3
  3 the Spire's lift to Plate Vault 952: Reid swept (hold_square), the tag battle beside Rook
    (FIXER_ILANA 1 + FIXER_VEX 2, LEADER_ROOK 61 as partner); with rush_vault, Reid swept in the square after
  3 the morning: Reid in the Center (182), then Roman, Orin's relief airship, Tessa's proof    -> 4
  4 END OF ACT I; V101 STORY_ACT 2, V102 STORY_CHAPTER 5 (the Brass Road west opens: 180 -> 612)
During the blackout the League Field Medic heals for free on the Concourse, and the Center and the Arcade stay dark
unless #18 (the Arcade's Rotom) was done.

Lines are the script's; lines it doesn't have are marked `# filler` for Gemini to rewrite.

    python3 -I layouts/story_reboot_ch4.py && python3 -I build.py 180 182 183 185 186 193 952 --no-preview
"""
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHAKE, FLASH, TURN, extra      # the stage business
from story_reboot_ch2 import spec_event

TAG = 'reboot_ch4'
STEP = 'RB_CH4_STEP'
NAMES.update({'HARLAN': 'Harlan', 'ROOK': 'Rook', 'ILANA': 'Ilana', 'VEX': 'Vex', 'MINA': 'Mina', 'MILA': 'Mila',
              'ROMAN': 'Roman', 'ORIN': 'Orin', 'TESSA': 'Tessa', 'REID': 'Reid'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH4_STEP >= n
def C(expr): return {'comment': 'Condition: %s' % expr}
CH4 = {'var': ['STORY_CHAPTER', 4]}
HOLD = 'pf_chose?(:ch4_lumen_split, :hold_square)'
RUSH = 'pf_chose?(:ch4_lumen_split, :rush_vault)'
DARK = {'tone': [-82, -82, -60, 28, 12]}
BLACK = [{'tone': [-255, -255, -255, 0, 20]}, {'wait': 24}]


# ---- 186: the Gala Hall backstage (4.1) -------------------------------------------------------------------------------
def gala():
    meet = [IF('$game_variables[153] == 0', [
        S('pfm_face("RB Harlan", :player) rescue nil'),
        P('HARLAN', 'neutral', "Lost the main corridor? Exhibition floor's one flight down."),
        N('Harlan', '...Four badges on the clip, or working on the fourth?'),
        CH(["Working on Lumen's Gym.", 'What kind of Pokémon is that?'],
           [[P('HARLAN', 'happy', "Rook's good. Doesn't waste motion. Listen to his tempo when the lights shift.")],
            [P('HARLAN', 'neutral', 'An old friend with a long memory. Likes quiet rooms better than crowds.')]], cancel=0),
        P('HARLAN', 'neutral', "Ground under this city's humming louder than it did ten years ago."),
        N('Harlan', 'Win your badge cleanly, \\PN. And keep your team rested tonight.'),
        MV('RB Harlan', ['turn_right']),
        SETV(1)])]
    near = [(19, 8), (20, 9), (21, 9)]
    return ([ev('RB Harlan', (20, 8), page(meet, 'HARLAN', 'right', cond=CH4)),
             ev('RB Zygarde 10%', (21, 8), page([SE('Cries/ZYGARDE')], 'Followers/ZYGARDE_1', 'left', cond=CH4))]
            + [ev('RB Backstage %d' % (i + 1), t, page([], through=True), page(meet, cond=CH4, trigger='touch', through=True),
                  page([], cond=AT(1), through=True)) for i, t in enumerate(near)])


def spire():
    door = [SE('Door enter'), {'transfer': {'map': 186, 'x': 13, 'y': 17, 'dir': 'up'}}]
    return [ev('RB Gala door', (12, 5), page(['Private lift to the Spire Promenade. A brass plaque reads: FESTIVAL COUNCIL — EXHIBITION PREVIEW.']),  # Gemini, CH2_4_FILLER_LINES.md
               page(door, cond=CH4, trigger='touch'))]      # a walkable tile with no sprite: the lift runs as you step in


# ---- 193: Gym 4, Rook (the built gym; his stream lines, less the old Act I's Larch, Juno and gala) -------------------
OLD_ROOK = ('LARCH', 'JUNO', 'RIVAL2', 'gala', 'Gala', 'never glowed', 'hummed in Saltmere', 'tea lady',
            'Rotom, get that', 'special edition', 'The PC sets it into the case')        # the old badge case's chord; and "(...)" narration


def rook():
    e = copy.deepcopy(spec_event('193_circuit_gym_193.yaml', 193, 'Rook'))
    e.pop('story', None)
    e['name'] = 'RB Rook'

    def keep(c):
        if isinstance(c, str): return not (any(w in c for w in OLD_ROOK) or c.startswith('('))
        if isinstance(c, dict) and c.get('var') and c['var'][0] == 'CH5_STEP': return False
        return True

    def walk(cmds):
        out = []
        for c in cmds:
            if not keep(c): continue
            if isinstance(c, dict) and 'if' in c:
                c = dict(c, then=walk(c.get('then') or []), **({'else': walk(c['else'])} if 'else' in c else {}))
            if isinstance(c, dict) and 'award_badge' in str(c.get('script', '')):
                out.append('You received the ARCLIGHT BADGE.')        # before the award, which announces the new level cap
            out.append(c)
        return out
    e['pages'][0]['commands'] = walk(e['pages'][0]['commands'])
    e['pages'][1]['commands'] = [P('ROOK', 'happy', "Arclight Badge looks electric on you! Crash early tonight—tomorrow's gonna blow the roof off.")]  # Gemini, CH2_4_FILLER_LINES.md (Arclight for "Circuit")
    return [e]


# ---- 183: the Arcade's runaway Rotom (#18) --------------------------------------------------------------------------
def arcade():
    boss = [IF('pfm?(:sq18_arcade_rotom_done)',
               [N('Arcade Floor Manager', "Tills are singing, PCs are humming, and even that third Rotom's behaving—mostly.")],  # Gemini, CH2_4_FILLER_LINES.md
               [IF('pfm_count(:sq18_rotom) >= 3',
                   [N('Arcade Floor Manager', "Power's steady! Take this Light Clay—our PCs and Mart counters stay open right "
                                              'through the night!'),
                    S('pbReceiveItem(:LIGHTCLAY)'),
                    N('Arcade Floor Manager', 'Funny—that third Rotom kept staring at your Pokédex.'),
                    N('Arcade Floor Manager', "Leave your number. If it won't settle, I'll call you with a Rotom Catalog!"),
                    S('pfm_set(:sq18_arcade_rotom_done)'), S('$game_map.need_refresh = true')],
                   [N('Arcade Floor Manager', 'Those little plasma gremlins bolted out of the basement relays the minute the grid '
                                              'flickered!'),
                    N('Arcade Floor Manager', 'Coax all three out of the cabinets and I can keep the PC terminals and Mart registers '
                                              'alive all night!')])])]
    rotom = [SE('Cries/ROTOM'), MV('self', ['through_on', {'jump': [0, 0]}, 'down', {'opacity': 0}]),
             S('pfm_add(:sq18_rotom)'), {'selfswitch': ['A', True]}]
    return ([ev('RB Arcade Floor Manager', (3, 7), page(boss, 'NPC 10', 'right'))]
            + [ev('RB Arcade Rotom %d' % (i + 1), at, page(rotom, 'Followers/ROTOM', 'down', step=True), page(HIDE, cond={'self': 'A'}))
               for i, at in enumerate([(6, 4), (10, 4), (14, 6)])])


# ---- 180: the Concourse ------------------------------------------------------------------------------------------------
def concourse():
    blackout = [                                   # out of the gym and onto the fountain plaza, where the others wait
        {'tone': [-255, -255, -255, 0, 12]}, {'wait': 12},
        {'transfer': {'map': 180, 'x': 46, 'y': 30, 'dir': 'up'}}, {'wait': 6},
        {'tone': [-30, -30, -10, 10, 16]}, {'wait': 20},
        SE('PC close'), {'tone': [-50, -50, -38, 20, 8]}, {'wait': 16},
        SE('PC close'), DARK, {'wait': 12},
        SE('Cries/MAGNEMITE'),
        N('Mina', 'Reid! The lights—something\'s shaking under the street!'),
        P('ROOK', 'angry', "Off the tram tracks! Some bastard just blew the deep-vault breakers under the Spire!"),
        P('TESSA', 'shocked', '...The Lumen Exhibition pull.'),
        P('MILA', 'angry', 'Wait—you knew?! Never mind, half the square\'s boxed in by panicked Electric-types!'),
        P('ROOK', 'serious', "Listen tight! That breach isn't a grid fault—somebody's cutting straight into the Plate Vault under the Spire!"),
        N('Rook', 'Mila, Tessa—can you hold the east alley so civilians get clear of the sparking wilds?'),
        P('MILA', 'serious', 'Count on it! Come on, Mudsdale—nobody gets left behind in this dark!'),
        P('TESSA', 'serious', 'Right behind you. Watch the west fountain, Reid!'),
        MV('RB Mila (night)', ['through_on', 'right', 'right', 'right', {'opacity': 0}], wait=False),
        MV('RB Tessa (night)', ['through_on', 'right', 'right', 'right', {'opacity': 0}]),
        P('ROOK', 'serious', "I need ONE trainer down in the Plate Vault with me right now—and ONE holding Mina's side of the square!"),
        P('REID', 'serious', "You call it, \\PN! Whichever post you don't take, I've got covered!"),
        CH(["Hold Mina's square with the civilians.",
            'Rush the Plate Vault with Rook.',
            'Dive down the service shaft alone before Rook grounds the grid.'],
           [[S('pf_choose(:ch4_lumen_split, :hold_square)'),
             P('REID', 'serious', "Got it! Stay with \\PN, Mina—I'll beat those thieves straight to the vault door!"),
             N('Mina', "Reid, wait for Warden Rook! Don't run ahead by yourself!"),
             P('REID', 'happy', 'Hey—when have I ever lost a sprint? Right behind you, Rook!'),
             MV('RB Reid (night)', ['through_on', 'up', 'up', 'up', 'up', {'opacity': 0}])],
            [S('pf_choose(:ch4_lumen_split, :rush_vault)'),
             P('REID', 'serious', "Good! Go shut 'em down with Rook—I'm not letting a single thing touch Mina or this square!"),
             N('Mina', 'Be careful, \\PN! Bring the lights back on!'),
             P('ROOK', 'serious', "On my heel, \\PN! Service lift's still running on backup cells—MOVE!")],
            [P('ROOK', 'shocked', "\\PN—WAIT! I haven't grounded the secondary busbars yet—the Zap Plate's live!"),
             SE('Anim/Thunderbolt'),
             P('ILANA', 'neutral', 'Seal the service hatch, Vex. Nobody survives a raw Plate arc in an ungrounded shaft.'),
             S('Prismfall.game_over(:GO_RB_VAULT_ALONE)')]], cancel=0),
        MV('RB Rook (night)', ['through_on', 'up', 'up', 'up', 'up', {'opacity': 0}]),
        SETV(3)]
    # 4.4 -> the Spire's service lift (85,12): the Medic on the plaza heals on the way (the script's anchor)
    lift = [IF('!pfm?(:rb_ch4_vault)', [
        IF(HOLD, [SE('Anim/Thunderbolt'),
                  P('ROOK', 'angry', "\\PN! Reid went through the vault hatch alone! Get down here NOW!")]),
        SE('Door enter')] + BLACK + [{'transfer': {'map': 952, 'x': 12, 'y': 17, 'dir': 'up'}}])]
    medic = [N('League Field Medic', "Grid's down across the whole Concourse—don't try walking into trouble with tired partners!"),
             N('League Field Medic', 'Hold still two seconds. Let me get your whole team back to full strength.'),
             SE('Heal'), {'heal': True},
             N('League Field Medic', 'All patched up. Stay sharp out there!')]
    dark_doors = [IF('!pfm?(:sq18_arcade_rotom_done)',
                     ["Power's out — the doors won't budge! A League Field Medic is healing teams out on the Concourse.", BACK])]  # Gemini, the playtest REPORT.md P1
    swept = [IF('!pfm?(:rb_ch4_square)', [
        {'tone': [-82, -82, -60, 28, 0]}, {'wait': 10},
        SE('Anim/Thunderbolt'),
        P('REID', 'angry', "Stop right there! You're not walking through this square with Lumen's power!"),
        N('Mina', 'Reid—wait for \\PN and Warden Rook!'),
        P('REID', 'serious', 'Stay behind me, Mina! I promised I\'d hold this post!'),
        P('ILANA', 'neutral', 'Move aside, child. You are out of your depth.'),
        SE('Battle recall'), {'wait': 18}, SE('Battle recall'), {'wait': 18}, SE('Battle recall'),
        N('Mina', "Reid—stop, please! Stoutland can't stand up—!"),
        P('REID', 'panic', "...No. No, I'm—I had four badges' worth of training—how did I not even take ONE—?!"),
        P('ILANA', 'neutral', "You stood in the doorway. That's all it took."),
        SE('Cries/MILOTIC'),
        MV('RB Ilana (square)', ['through_on', 'left', 'left', 'left', {'opacity': 0}]),
        S('pfm_set(:rb_ch4_square)'), S('$game_map.need_refresh = true')] + BLACK + [S('pfm_set(:rb_ch4_night_over)'),
                                                 {'transfer': {'map': 182, 'x': 12, 'y': 15, 'dir': 'up'}}])]
    # The street outside the Center. The relief ship comes down off to the left: Orin first, Ilana and Milotic behind him, his people
    # with the lamps; half the street comes to look. Tessa's next to you by then.
    ROM, ORI, TES, MIL, ILA, MILO = 'RB Roman', 'RB Orin (airship)', 'RB Tessa (morning)', 'RB Mila (morning)', 'RB Ilana (morning)', 'RB Milotic (morning)'
    CRATE, LAMPS, HANDS, CROWD = 'RB Relief crate', ['RB Relief lamp %d' % i for i in (1, 2)], ['RB Relief hand %d' % i for i in (1, 2)], ['RB Onlooker %d' % i for i in (1, 2, 3, 4)]
    morning = [IF('$game_variables[153] < 4', [
        {'wait': 10}, TURN('player', 'right'), TURN(ROM, 'left'),
        P('ROMAN', 'deadpan', 'Four rookies and a Gym Leader, and two thieves still walked out with what they came for.'),
        N('Roman', "Don't look at me like that. I'm not blaming you for being weak—you're four badges in."),
        P('ROMAN', 'neutral', 'I\'m blaming whoever told your friend inside that enthusiasm beats preparation.'),
        N('Roman', 'Roman. Heading west onto the Brass Road toward Duneholt.'),
        P('ROMAN', 'smug', "If you're still walking this circuit next week, \\PN, don't bring speeches. Bring six real Pokémon."),
        MV(ROM, ['through_on', 'down 2', 'left 11', {'opacity': 0}]), TURN('player', 'left'),
        SE('Fly'), SHAKE(4, 5, 40), {'wait': 26}, *[MV(n, ['through_on', 'wait %d' % (4 * i), {'speed': 4}, 'left 5', 'turn_left'], wait=False) for i, n in enumerate(CROWD)],
        MV(TES, ['right', 'turn_left']), *[MV(n, ['through_on', {'opacity': 255}, 'right %d' % k, 'turn_right'], wait=False) for n, k in zip(HANDS, (1, 2))],
        MV(ILA, ['through_on', 'wait 26', {'opacity': 255}, 'right 3', 'down', 'turn_right'], wait=False), MV(MILO, ['through_on', 'wait 34', {'opacity': 255}, 'right 2', 'down', 'turn_right'], wait=False),
        MV(ORI, ['through_on', {'opacity': 255}, 'right 5', 'down', 'right 2', 'turn_right']), {'waitmove': True}, SE('GUI storage put down'), *[MV(n, [{'opacity': 255}], wait=False) for n in [CRATE] + LAMPS], {'wait': 8},
        P('ORIN', 'neutral', 'Warden Rook. Citizens of Lumen. Our generators are wired to every clinic and housing block.'),
        N('Orin', 'Last night proves one hard truth: Velmora\'s old sanctuaries can no longer sit unguarded.'),
        N('Orin', "Tomorrow I am asking Crownhaven's Council to charter an Emergency Safety Mandate."),
        N('Orin', 'No city in Velmora should ever wake up in the dark again.'),
        SE('Switch'), *[MV(n, ['turn_right', 'wait 3', 'turn_up'], wait=False) for n in LAMPS], FLASH(255, 230, 160, 130, 16), {'wait': 8}, SE('Crowd cheer'),
        *[MV(n, ['wait %d' % (2 * i), {'jump': [0, 0]}, 'wait 3', {'jump': [0, 0]}], wait=False) for i, n in enumerate(CROWD)], {'waitmove': True}, TURN(MIL, 'left'),
        P('MILA', 'neutral', '...Well. At least somebody in Crownhaven actually showed up with real lamps instead of letters.'),
        IF('pf_chose?(:tessa_ch2, :ledger)',
           [MV(TES, ['turn_right', 'wait 6', 'turn_left']),
            P('TESSA', 'shocked', '...\\PN. Look at the crate beside his boot.'),
            N('Tessa', 'Same Directorate wax crest. Same ink stamp as the resonance cages in Gossamer Wood.'),
            P('TESSA', 'serious', 'The man handing out emergency lamps is the exact man who paid to steal the Zap Plate.')],
           [SE('Cries/MILOTIC'),
            P('TESSA', 'shocked', "...\\PN. Don't move. Look at the ramp."),
            N('Tessa', 'That Milotic—that\'s the exact Pokémon that threw up the mist in Gossamer Wood when Vex ambushed me.'),
            P('TESSA', 'serious', "The woman who tore Reid apart last night just stepped off Director Orin Vey's relief ship.")]),
        TURN(TES, 'right'), TURN('player', 'left'),
        P('TESSA', 'serious', 'Say nothing out loud—half this square is cheering for him right now.'),
        N('Tessa', "Nobody's going to believe four rookies without proof that holds up in Crownhaven."),
        P('TESSA', 'neutral', "Next road west leads to Duneholt. Somebody there has to know what a Plate's for."),
        N('Tessa', "We keep climbing, find out why Orin's pulling these Plates, and refuse to let him write the ending."),
        SETV(4)] + BLACK + [
        S('pfm_card(:PF_RB_ACT1_END, "END OF ACT I", "Before the Ice Breaks")'),
        {'var': ['STORY_ACT', 2]}, {'var': ['STORY_CHAPTER', 5]},
        {'tone': [0, 0, 0, 0, 30]}])]
    night = C('var(153) >= 2 && !map_flag(:rb_ch4_night_over)')
    gym_shut = [("Rook's up at the Lumen Spire for the Exhibition preview! Circuit Gym's locked till he's back."),  # Gemini, CH2_4_FILLER_LINES.md
                S('pfm_set(:rb_ch4_gym_shut)'),          # the Main Quest's next line (Trials 142): up the Spire
                BACK]
    west = [SE('Door exit'), {'tone': [-255, -255, -255, 0, 10]}, {'wait': 10},
            {'transfer': {'map': 612, 'x': 55, 'y': 36, 'dir': 'up'}}, {'tone': [0, 0, 0, 0, 10]}]
    cast = [('RB Reid (night)', (46, 27), 'REID', 'down'), ('RB Mina (night)', (45, 27), 'MINA', 'down'),
            ('RB Tessa (night)', (48, 27), 'TESSA', 'left'), ('RB Mila (night)', (49, 26), 'MILA', 'left'),
            ('RB Rook (night)', (47, 24), 'ROOK', 'down')]
    return ([ev('RB Gym gate', (14, 23), page(gym_shut, trigger='touch', through=True), page([], cond=AT(1), through=True)),
             ev('RB Blackout', (1, 1), page([]), page(blackout, cond=AT(2), trigger='autorun'), page(HIDE, cond=AT(3))),
             ev('RB Night tone', (2, 1), page([]), page([night, DARK, {'wait': 200}], trigger='parallel'))]
            + [ev(n, at, page(HIDE), page([], spr, d, cond=AT(2)), page(HIDE, cond=AT(3))) for n, at, spr, d in cast]
            + [ev('RB League Field Medic', (48, 26), page(HIDE), page([night] + medic, 'NPC 26', 'down'))]
            + [ev('RB Spire lift', (85, 13), page([], through=True), page(lift, cond=AT(3), trigger='touch', through=True))]
            + [ev('RB Dark doors %d' % i, at, page([], through=True), page([night] + dark_doors, trigger='touch', through=True))
               for i, at in ((1, (25, 46)), (2, (40, 46)))]
            # 4.6b (rush_vault): Ilana comes up the vent into the square; Reid and Mina stand by the fountain
            + [ev('RB Reid swept (square)', (3, 1), page([]),
                  page([C('map_flag(:rb_ch4_vault) && !map_flag(:rb_ch4_square) && choice(:ch4_lumen_split) == :rush_vault')] + swept,
                       trigger='autorun')),
               ev('RB Reid (square)', (46, 27), page([]), page([C('map_flag(:rb_ch4_vault) && !map_flag(:rb_ch4_square)')], 'REID', 'up')),
               ev('RB Mina (square)', (45, 27), page([]), page([C('map_flag(:rb_ch4_vault) && !map_flag(:rb_ch4_square)')], 'MINA', 'up')),
               ev('RB Ilana (square)', (46, 25), page([]), page([C('map_flag(:rb_ch4_vault) && !map_flag(:rb_ch4_square)')], 'ILANA', 'down'))]
            # 4.7b: out of the Center in the morning
            + [ev('RB Morning after', (4, 1), page([]),
                  page([C('map_flag(:rb_ch4_reid_bench)')] + morning, trigger='autorun'), page(HIDE, cond=AT(4))),
               ev('RB Roman', (28, 46), page([]), page([C('map_flag(:rb_ch4_reid_bench)')], 'ROMAN', 'left'), page(HIDE, cond=AT(4))),
               ev('RB Orin (airship)', (17, 47), page([]), page([C('map_flag(:rb_ch4_reid_bench)')], 'ORIN', 'right', opacity=0, through=True),
                  page(HIDE, cond=AT(4))),
               *[extra(n[3:], at, sp, d, AT(3), AT(4), cond='map_flag(:rb_ch4_reid_bench)', hidden=h, step=n == MILO)
                 for n, at, sp, d, h in [(ILA, (17, 47), 'ILANA', 'right', True), (MILO, (17, 47), 'Followers/MILOTIC', 'right', True), (CRATE, (23, 48), 'pf_road_crate', 'down', True),
                                         (LAMPS[0], (21, 48), 'pf_suncourt_lamp', 'down', True), (LAMPS[1], (26, 47), 'pf_suncourt_lamp', 'down', True),
                                         (HANDS[0], (17, 46), 'trainer_MERIDIAN_AGENT_M', 'right', True), (HANDS[1], (17, 46), 'trainer_MERIDIAN_AGENT_F', 'right', True),
                                         (CROWD[0], (34, 47), 'NPC 04', 'left', False), (CROWD[1], (34, 48), 'NPC 11', 'left', False), (CROWD[2], (35, 46), 'NPC 09', 'left', False), (CROWD[3], (35, 48), 'NPC 19', 'left', False)]],
               ev('RB Tessa (morning)', (23, 46), page([]), page([C('map_flag(:rb_ch4_reid_bench)')], 'TESSA', 'right'),
                  page(HIDE, cond=AT(4))),
               ev('RB Mila (morning)', (27, 47), page([]), page([C('map_flag(:rb_ch4_reid_bench)')], 'MILA', 'left'),
                  page(HIDE, cond=AT(4)))]
            # the Brass Road west (Act II): the old exits opened with the old Chapter 6
            # (they land on the station plaza, 55,36: the old exits' 57,61 is a strip under the sand ridge that joins
            #  nothing but the way back - tools/audit/reboot_reach.py 612 57 61; the way back is in story_reboot_roads.py)
            + [ev('RB To the Meridian Mainline %d' % y, (0, y), page([]), page(west, cond={'var': ['STORY_CHAPTER', 5]}, trigger='touch'))
               for y in range(32, 38)])


# ---- 952: Plate Vault 952 (4.5 / 4.6a) ----------------------------------------------------------------------------------
def vault():
    # Ilana wants the Plate and nobody hurt for it (Gemini, 2026-12-27): the first the player sees of who she is
    shunt = [SE('Anim/Thunderbolt'), MV('RB Ilana (vault)', ['turn_right']),
             P('ILANA', 'angry', "Hands off the main shunt, Vex! Two grid techs are still riding lift B under that arc."),
             P('ILANA', 'serious', "Wait till their car clears the shaft. I sign off on clean extractions, not charred coats."),
             MV('RB Ilana (vault)', ['turn_down'])]
    reid_swept = [
        P('REID', 'panic', '...No. Come on, Stoutland—get up—one more hit—'),
        P('ILANA', 'neutral', 'Six. Clean sweep. Put your partner away before it actually gets hurt, boy.'),
        P('REID', 'angry', "Damn it—stop! You don't just walk out of here with our power—!"),
        P('ROOK', 'angry', 'Reid! Get back behind the pillar!'),
        P('VEX', 'smug', 'Look who finally found the stairs. Gym Leader and the rookie!'),
        *shunt,
        P('ILANA', 'neutral', 'Keep them off the lift for ninety seconds, Vex. I have our Plate.'),
        P('ROOK', 'serious', 'Not on my watch, lady! \\PN—two-on-two! Cut off their exit!')]
    rush = [P('ROOK', 'angry', 'Drop that Plate! You just knocked half a million people into the dark!'),
            *shunt,
            P('ILANA', 'neutral', 'Backup lamps hold till sunrise, Warden. Stay out of the lift shaft and nobody gets bruised.'),
            P('VEX', 'smug', "Two-on-two in the dark? Don't mind if I do!"),
            P('ROOK', 'serious', 'Stay sharp, \\PN—she\'s the real threat! Watch her Gardevoir!')]
    fight = ('pbRegisterPartner(:LEADER_ROOK, "Rook", 61); setBattleRule("canLose"); setBattleRule("field", :NEON_GRID); '
             'r = TrainerBattle.start(:FIXER_ILANA, "Ilana", 1, :FIXER_VEX, "Vex", 2); pbDeregisterPartner; r')
    after = [P('VEX', 'angry', 'Tch. Take the win. We already took what we came for!'),
             P('ILANA', 'neutral', "Well played, Warden. It doesn't change the outcome.")]
    lost = [P('VEX', 'smug', "Ha! Lights out for Lumen's shiny new rookie too!"),  # Gemini, CH2_4_FILLER_LINES.md
            P('ILANA', 'neutral', "Enough, Vex. We have the Plate—move."), {'heal': True}]
    gone = [SE('Anim/Teleport'), {'wait': 12},
            MV('RB Ilana (vault)', [{'opacity': 0}], wait=False), MV('RB Vex (vault)', [{'opacity': 0}]),
            P('ROOK', 'angry', '...Gone. Straight up the service shaft!'),
            S('pfm_set(:rb_ch4_vault)'), S('$game_map.need_refresh = true')]
    hold_end = BLACK + [S('pfm_set(:rb_ch4_square)'), S('pfm_set(:rb_ch4_night_over)'),
                        {'transfer': {'map': 182, 'x': 12, 'y': 15, 'dir': 'up'}}]
    rush_end = [P('ROOK', 'panic', 'Wait—that service shaft vents straight into the Fountain Square! Reid and Mina are right above us!')
                ] + BLACK + [{'transfer': {'map': 180, 'x': 46, 'y': 30, 'dir': 'up'}}]
    scene = [IF('!pfm?(:rb_ch4_vault)', [
        {'tone': [0, 0, 0, 0, 16]}, {'wait': 16},
        IF(HOLD, reid_swept, rush),
        IF(fight, after, lost),
        IF('pf_chose?(:ch4_lumen_split, :hold_square)', [MV('RB Reid (vault)', ['turn_down'])] + gone + hold_end, gone + rush_end)])]
    at3 = C('var(153) >= 3 && !map_flag(:rb_ch4_vault)')
    return [ev('RB Plate Vault', (2, 18), page([]), page([at3] + scene, trigger='autorun')),
            ev('RB Ilana (vault)', (12, 9), page([]), page([at3], 'ILANA', 'down')),
            ev('RB Vex (vault)', (13, 10), page([]), page([at3], 'VEX', 'down')),
            ev('RB Gardevoir (vault)', (11, 9), page([]), page([at3], 'Followers/GARDEVOIR', 'down', step=True)),
            ev('RB Reid (vault)', (12, 12), page([]), page([C('var(153) >= 3 && !map_flag(:rb_ch4_vault) && '
                                                              'choice(:ch4_lumen_split) == :hold_square')], 'REID', 'up')),
            ev('RB Rook (vault)', (11, 16), page([]), page([at3], 'ROOK', 'up'))]


# ---- 182: the Center in the morning (4.7a) -----------------------------------------------------------------------------
def center():
    bench = [IF('!pfm?(:rb_ch4_reid_bench)', [
        {'tone': [0, 0, 0, 0, 30]}, {'wait': 30},
        P('REID', 'sad', '...Hey, \\PN.'),
        N('Reid', "Nurse Joy said they're fine. Not even bruised. Just... didn't stand a chance."),
        P('REID', 'sad', "Six to zero. Didn't even scratch her first Pokémon."),
        IF(HOLD, [N('Reid', 'You held the square. Kept Mina safe. And I ran down those stairs like a hero and fell flat on my face.')],
           [N('Reid', 'You drove her out of the vault with Rook.'),
            N('Reid', 'Then she walked right into my lap, and Mina watched me fold in thirty seconds.')]),
        P('REID', 'neutral', "Don't give me the pep talk, \\PN. Seriously—don't."),
        N('Reid', "Mina's staying on with our aunt, down in the south wards. I'll see her settled. Then... catch up on the Brass Road, I guess."),
        P('REID', 'sad', "Go ahead outside. Someone's been waiting by the steps."),
        {'heal': True},
        S('pfm_set(:rb_ch4_reid_bench)'), S('$game_map.need_refresh = true')])]
    sat = C('map_flag(:rb_ch4_night_over) && var(153) < 4')
    return [ev('RB Morning in the Center', (1, 1), page([]), page([C('map_flag(:rb_ch4_night_over) && !map_flag(:rb_ch4_reid_bench)')]
                                                               + bench, trigger='autorun')),
            ev('RB Reid (bench)', (3, 12), page([]), page([sat], 'REID', 'up')),
            ev('RB Mina (asleep)', (1, 12), page([]), page([sat], 'MINA', 'right'))]


def main():
    SL.patch('186_meridian_gala.yaml', 186, gala(), tag=TAG)
    SL.patch('185_meridian_spire.yaml', 185, spire(), tag=TAG)
    SL.patch('193_circuit_gym_193.yaml', 193, rook(), tag=TAG)
    SL.patch('182_lumen_pc_arcade.yaml', 183, arcade(), tag=TAG)
    SL.patch('180_lumen_concourse.yaml', 180, concourse(), tag=TAG)
    SL.patch('952_meridian_plate_vault.yaml', 952, vault(), tag=TAG)
    SL.patch('182_lumen_pc_arcade.yaml', 182, center(), tag=TAG)
    print('story_reboot_ch4: Chapter 4 laid on 7 maps')


if __name__ == '__main__':
    main()
