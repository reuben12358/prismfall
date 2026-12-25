"""Story reboot, Chapter 2 "Threads Under Tension": Gemini's story/51_REBOOT_SCRIPT_CH2.md on the maps (Claude, 2026-12-16).

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb). The old events it replaces are in Prismfall::Reboot::RETIRED (Chapter 2 block): they stay on the
maps for the old story until the cut-over.

Steps (V151 RB_CH2_STEP, the script's numbers):
  0 the Weavers' Road: #9 the salt-pans (541), the wreckers' cache (541), #13 the snagged wagon (552), all optional
  0 Tamsin and Juno in Gossamer Wood (524): #12, three broods guided north; Silver Powder + Sun Stone   -> 1
    (the Loomhouse door opens; the forest-road cordons on 524 / 521, the Windfall shortcut, open)
  1 Reid at Briarwick's south gate (120): RIVAL_REID 2                                                -> 2
  2 the Loomhouse lobby (130, gen_loomhouse.py): black screen, the card, pf_interlude_start(6)         -> 3
  3 Tessa: Gossamer Wood (524) -> the shrine (529): Ilana and Vex; the ledger or the ambush (FIXER_VEX 1, can lose),
    :tessa_ch2; pf_interlude_end, back in the lobby                                                    -> 4
  4 Gym 2 (131, built): the badge (053's badge hook)                                                   -> 5
  5 Briarwick's north gate (120): Badge 2 opens the Hoar Road; V102 STORY_CHAPTER = 3 on the way through

Lines are the script's. Short lines the script doesn't have (a repeat line, a loss branch, a note on a shut door) are
marked `# filler` for Gemini to rewrite. The old companion Juno's lines on events this layer clones (the cordons) are
left off: she isn't walking with you in the reboot.

    python3 -I layouts/story_reboot_ch2.py && python3 -I build.py 120 130 521 524 529 541 552 --no-preview
"""
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHAKE, BUBBLE, TURN, WALK, extra      # the stage business

TAG = 'reboot_ch2'
STEP = 'RB_CH2_STEP'
V = '$game_variables[151]'
NAMES.update({'TAMSIN': 'Tamsin', 'ILANA': 'Ilana', 'VEX': 'Vex'})
SPECS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'specs')


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH2_STEP >= n


def spec_event(spec_file, mid, name):
    """an event of a spec as the map's own layout wrote it (a layer's clone keeps Gemini's lines)"""
    for d in yaml.safe_load_all(open(os.path.join(SPECS, spec_file), encoding='utf-8')):
        if d and d.get('id') == mid:
            for e in d.get('events') or []:
                if e.get('name') == name: return e
    raise SystemExit('story_reboot_ch2: no %r on map %d' % (name, mid))


def clone(spec_file, mid, name, old_cond, new_cond):
    """RB copy of an old event whose opening condition belongs to the old story (V105, the Glasswood): the same pages,
    the condition swapped, the companion Juno's lines left off"""
    e = yaml.safe_load(yaml.safe_dump(spec_event(spec_file, mid, name)))
    e.pop('story', None)
    e['name'] = 'RB ' + name
    for p in e.get('pages') or []:
        if p.get('cond') == old_cond: p['cond'] = new_cond
        p['commands'] = [c for c in p.get('commands') or [] if not (isinstance(c, str) and c.startswith('\\pf[JUNO'))]
    return e


BV = {'var': ['BRIARWICK_GLASSWOOD', 1]}


# ---- 541: the Grey Saltings ----------------------------------------------------------------------------------------
def saltings():
    fight = S('pfm_set(:rb_salt_pans_won) if Prismfall::Reboot.wild_pair([[:DRIFLOON, 25, 1], [:GRIMER, 27, 0]], :BEACH)')
    warden = [IF('pfm?(:sq09_salt_pans_done)',
                 [N('Salt-Pan Warden', "Sluice is running sweet and clear. Packet skipper's already scraping barnacles off the hull.")],  # Gemini, CH2_4_FILLER_LINES.md
                 [N('Salt-Pan Warden', "Hey—trainer! Sluice gates are jammed solid since yesterday's squall!"),
                  N('Salt-Pan Warden', 'A wild Velmoran Drifloon and a foul-tempered Grimer moved right into the brine-chutes!'),
                  N('Salt-Pan Warden', "Too riled up to catch—just drive 'em back out past the flats before the whole harvest sours!"),
                  SE('Cries/DRIFLOON'),
                  fight,
                  IF('pfm?(:rb_salt_pans_won)',
                     [N('Salt-Pan Warden', 'Ha! Hear that rush? Sluice is clear!'),
                      # TM18 Rain Dance, not Water Pulse: Marisol gives TM03 at Gym 3 (Gemini, playtest REPORT.md 3.2)
                      N('Salt-Pan Warden', "Take this Rain Dance TM—if the sky won't flush the pans, your team can!"),
                      S('pbReceiveItem(:TM18)'),
                      N('Salt-Pan Warden', "Packet skipper only sails once you've got Ebbmouth's Badge Three, mind, so keep climbing!"),
                      S('pfm_set(:sq09_salt_pans_done)')],
                     [N('Salt-Pan Warden', "They're still clogging the chutes! Catch your breath and send 'em packing."),  # Gemini, CH2_4_FILLER_LINES.md
                      {'heal': True}])])]
    shut = ['A heavy brass padlock stamped "SALTMERE HARBOUR OFFICE." Won\'t budge without the dockmaster\'s key.']
    opened = [SE('Door enter'),
              'The Saltmere Harbour Office Key clicks cleanly in the lock! Inside lie old wreckers\' salvage goods.',
              SE('item_get'),
              S('pbReceiveItem(:NUGGET)'), S('pbReceiveItem(:RARECANDY)'), S('pbReceiveItem(:HEARTSCALE)'),
              S('pfm_set(:sq_wreckers_cache_opened)'), {'selfswitch': ['A', True]}]
    cache = [IF('$bag.has?(:SALTMEREHARBOURKEY)', opened, shut)]
    # the cache sits on a walkable tile with no sprite: Essentials only runs such an event for a player standing on it,
    # so it opens when you step onto it
    return [ev('RB Salt-Pan Warden', (28, 60), page(warden, 'NPC 17', 'down')),
            ev("RB Wreckers' cache", (4, 83), page(cache, trigger='touch', through=True),
               page(['The ironbound strongbox hangs open. Nothing inside now but salt crust and tar.'], cond={'self': 'A'}))]  # Gemini, CH2_4_FILLER_LINES.md


# ---- 552: the Dyers' Ford ------------------------------------------------------------------------------------------
def ford():
    merchant = [IF('pfm?(:sq13_snagged_wagon_done)',
                   [N('Dye Merchant', "Axle's spinning free and the indigo stayed dry. Watch the willow boughs ahead.")],  # Gemini, CH2_4_FILLER_LINES.md
                   [N('Dye Merchant', "Whole axle's wrapped tight in fresh silk! Something big dropped straight out of the willows!"),
                    MV('RB Ford Ariados', [{'opacity': 255}, {'jump': [0, 0]}]),
                    SE('Cries/ARIADOS'),
                    S('Prismfall::Bosses.wild_battle(:DYERS_ARIADOS)'),
                    IF('$game_variables[1] == 1',
                       [MV('RB Ford Ariados', [{'jump': [0, -1]}, {'opacity': 0}]),
                        N('Dye Merchant', 'Whew! Thought my indigo bolts were going straight into the river!'),
                        N('Dye Merchant', 'Take this Shed Shell and an Aerial Ace TM—a clean pivot out and a strike that never misses!'),
                        S('pbReceiveItem(:SHEDSHELL)'), S('pbReceiveItem(:TM40)'),
                        S('pfm_set(:sq13_snagged_wagon_done)')],
                       [MV('RB Ford Ariados', [{'opacity': 0}]),
                        N('Dye Merchant', "It swung straight back into the willows! Patch up—it'll drop again any second."),  # Gemini, CH2_4_FILLER_LINES.md
                        {'heal': True}])])]
    return [ev('RB Dye Merchant', (41, 30), page(merchant, 'NPC 05', 'up')),
            ev('RB Ford Ariados', (41, 29), page([], 'Followers/ARIADOS', 'down', through=True, opacity=0, step=True))]


# ---- 524: Gossamer Wood --------------------------------------------------------------------------------------------
MET_JUNO = 'pfm?(:ch1_juno_met) || pfm?(:ch1_juno_j0_done)'     # Juno's optional spar on Windfall Row (Ch1, J0)


def wood():
    TAM, JUN, SEW = 'RB Tamsin', 'RB Juno', ['RB Loose brood %d (Clearing)' % i for i in (1, 2, 3)]
    intro = [*WALK(31, 35, 'up', first='x'), TURN(TAM, 'up', wait=False), TURN(JUN, 'right', wait=False), SE('Cries/SEWADDLE'),
             *[MV(n, ['through_on', 'wait %d' % (6 * i), {'opacity': 255}, {'jump': [0, 1]}, 'wait 6', 'turn_up'], wait=False) for i, n in enumerate(SEW)], {'waitmove': True},
             *[MV(n, ['wait %d' % (5 * i), 'up 5', {'opacity': 0}], wait=False) for i, n in enumerate(SEW)],
             P('TAMSIN', 'sad', "Easy now, little ones... north through the high boughs. Nobody's cutting your canopy."),
             P('JUNO', 'neutral', "Tamsin, listen to this root-bark—it's humming!"),
             SE('Anim/Earth1'), SHAKE(1, 3, 40), TURN(TAM, 'right'), {'wait': 10}, TURN(JUN, 'left'),
             N('Juno', "Same faint tremor my aunt's notes logged off Saltmere's tide-charts last month."),
             BUBBLE(TAM, 3), {'wait': 8}, S('pfm_face("RB Tamsin", :player) rescue nil'),
             P('TAMSIN', 'neutral', 'Oh—a circuit challenger. Mind your footing; my silk-moth colonies are bolting out of the '
                                    'south grove.'),
             S('pfm_face("RB Juno", :player) rescue nil'),
             # J0 (Windfall Row, Ch1) is optional: a player who skipped it hasn't met Juno yet
             IF(MET_JUNO, [P('JUNO', 'happy', '\\PN! Fancy running into you under half a tonne of spider-silk!')],
                [P('JUNO', 'happy', "Oh—hullo! I'm Juno Hale, botanical courier. Fancy meeting a trainer under half a tonne of "
                                    'spider-silk!')]),                                                   # filler (Gemini)
             N('Juno', 'Tamsin shut the Loomhouse till these nests settle. Something south spooked the whole brood.'),
             P('TAMSIN', 'serious', "Wild Bug-types don't abandon healthy cocoon-trees for no reason."),
             IF(MET_JUNO, [N('Tamsin', 'Lend me two steady hands, \\PN? Help guide these three stray broods north along the lanterns.')],
                [N('Tamsin', 'Lend me two steady hands? Help guide these three stray broods north along the lanterns.')]),
             S('pfm_set(:sq12_tamsin_met)'), S('$game_map.need_refresh = true')]
    done = [SE('Cries/SEWADDLE'),
            P('TAMSIN', 'happy', 'There. Hear the branches go quiet again? Thank you—both of you.'),
            # the script's Sun Stone would evolve a Velmoran Sunkern into Sunflora (Grass / Fire): a Fire answer handed over
            # just before Tamsin, whose Fire is gated (design/warden_gates.json). The proposal's #12 reads "Sun/Moon Stone"
            N('Tamsin', 'Take this Silver Powder and a Moon Stone—freshly shed from the upper boughs.'),
            S('pbReceiveItem(:SILVERPOWDER)'), S('pbReceiveItem(:MOONSTONE)'), S('pfm_set(:sq12_moth_nests_done)'),
            P('JUNO', 'neutral', 'Still bothers me, though. Moss doesn\'t hum on its own—something deeper under Briarwick is '
                                 'vibrating.'),
            N('Juno', "I'm taking root-cuttings south toward Wormwood Lea next. If you find out what shook these woods, tell me!"),
            P('TAMSIN', 'neutral', 'The Loomhouse is open again, \\PN—and I\'ve unlatched the Windfall shortcut gate.'),
            N('Tamsin', "Come find me on the Canopy floor when you're ready for Badge Two."),
            MV('RB Tamsin', ['through_on', 'right', 'right', 'up', 'up', 'up', {'opacity': 0}], wait=False),
            MV('RB Juno', ['through_on', 'down', 'down', 'down', 'down', {'opacity': 0}]),
            SETV(1)]
    tamsin = [IF('!pfm?(:sq12_tamsin_met)', intro,
                 [IF('pfm_count(:sq12_broods) >= 3', done,
                     [N('Tamsin', 'Three silk broods wandered south. Follow the paper lanterns and guide them home gently.')])])]  # Gemini, CH2_4_FILLER_LINES.md
    brood = [SE('Cries/SEWADDLE'), MV('self', ['through_on', {'jump': [0, 0]}, 'up', 'up', {'opacity': 0}]),
             S('pfm_add(:sq12_broods)'), {'selfswitch': ['A', True]}]
    met = {'comment': 'Condition: map_flag(:sq12_tamsin_met)'}
    broods = [ev('RB Brood %d' % (i + 1), at, page([]), page([met] + brood, sprite, 'down', step=True), page(HIDE, cond={'self': 'A'}))
              for i, (at, sprite) in enumerate([((16, 77), 'Followers/SEWADDLE'), ((23, 85), 'Followers/LEDYBA_1'),
                                                ((36, 43), 'Followers/SEWADDLE')])]
    # Tessa's section opens here (2.7): the lobby (130) sends her to the shrine path; the hum, then on into 529
    hum = [{'tone': [0, 0, 0, 0, 20]}, {'wait': 20},
           P('TESSA', 'neutral', 'Reid can brag in the lobby all afternoon.'),
           N('Tessa', "Silk-moths don't bolt out of ancient trees because of bad weather."),
           SE('Anim/Thunder Wave'),
           P('TESSA', 'angry', 'There it is. Right behind the old stone shrine.'),
           N('Tessa', "Come on, Flaaffy. Let's see who's rattling Briarwick's roots."),
           {'selfswitch': ['A', True]},
           MV('player', ['up']),
           SE('Door exit'), {'tone': [-255, -255, -255, 0, 12]}, {'wait': 12},
           {'transfer': {'map': 529, 'x': 17, 'y': 28, 'dir': 'up'}}]
    # stepping into the clearing from the south plays Tamsin's scene (talking to her or Juno does too)
    nest = strips('RB Nest clearing', [(x, 37) for x in range(28, 34)], None, [IF('!pfm?(:sq12_tamsin_met)', intro)])
    for e in nest: e['pages'].append(page([], cond=AT(1), through=True))
    cordon = [clone('524_gossamer_wood.yaml', 524, 'Accord cordon %d' % i, BV, AT(1)) for i in (1, 2, 3)]
    notice = {'type': 'sign', 'name': 'RB Cordon notice', 'at': [43, 103], 'post': False,
              'text': 'TRAIL CLOSED — WARDEN ORDER. Silk-moth broods disturbed on the Gossamer road. Stay clear.'}  # Gemini, CH2_4_FILLER_LINES.md
    return ([ev('RB Tamsin', (30, 33), page([], 'TAMSIN', 'down'), page(tamsin, 'TAMSIN', 'up'), page(HIDE, cond=AT(1))),
             ev('RB Juno', (32, 34), page([], 'JUNO', 'left'), page([IF('!pfm?(:sq12_tamsin_met)', intro,
                                                                       [N('Juno', "Tamsin raises every brood in these woods by hand. Listen to her and they won't panic.")])],  # Gemini, CH2_4_FILLER_LINES.md
                                                                    'JUNO', 'left'), page(HIDE, cond=AT(1))),
             ev('RB Tessa tracks the hum', (14, 9), page([], through=True),
                page(hum, cond=AT(3), trigger='autorun', through=True), page(HIDE, cond={'self': 'A'}))]
            + nest + [extra(n[3:], at, 'Followers/SEWADDLE', 'up', None, AT(1), step=True) for n, at in zip(SEW, ((30, 31), (31, 30), (29, 31)))] + broods + cordon + [notice])


# ---- 521: Windfall Row, the forest-road cordon (opens with Tamsin's all-clear) ---------------------------------------
def windfall():
    f = '521_windfall_row.yaml'
    return ([clone(f, 521, 'Forest Cordon Guard %d' % i, BV, AT(1)) for i in (1, 2, 3)]
            + [clone(f, 521, 'Forest-road cordon %d' % i, BV, AT(1)) for i in (1, 2, 3)]
            + [clone(f, 521, 'Cordon Warden', BV, AT(1))])


# ---- 120: Briarwick ------------------------------------------------------------------------------------------------
def briarwick():
    latch = [N('Loomhouse door', "Pinned to the latch: 'Loomhouse closed till the silk broods calm. Out in Gossamer Wood. "
                                 "—Tamsin'"),  # Gemini, CH2_4_FILLER_LINES.md
             BACK]
    gate = [N('Briarwick Kid', "Four straight matches without even calling a switch?! Where'd you learn to battle like that?"),
            P('REID', 'happy', "Ha—just keeping pace with my partners! Here, grab a Berry for your Caterpie, buddy."),
            MV('RB Briarwick Kid 1', ['through_on', 'up', 'up', 'up', {'opacity': 0}], wait=False),
            MV('RB Briarwick Kid 2', ['through_on', 'up', 'up', 'up', {'opacity': 0}]),
            S('pfm_face("RB Reid", :player) rescue nil'),
            P('REID', 'happy', "\\PN! Perfect timing! Just finished sweeping a road-warm-up gauntlet in the square!",
              'exclaim', 'RB Reid'),
            N('Reid', 'Got my whole squad rolling now—picked up Shinx, Buizel, and a stubborn Mudbray on the way up.'),
            P('REID', 'neutral', "Look, before we both step into Tamsin's Loomhouse—let's run it back for real. Four-on-four!"),
            N('Reid', "No holding back this time. Show me what Dorian's badge taught you!"),
            IF('setBattleRule("canLose"); TrainerBattle.start(:RIVAL_REID, "Reid", 2)',
               [P('REID', 'shocked', '...Huh. You\'ve been training.'),
                P('REID', 'happy', 'Good! Means I have to work harder—would\'ve been boring if I ran away with the whole circuit!')],
               [P('REID', 'happy', "Ha! Point to me! Don't sweat it—Tamsin's webs won't cut you any slack either."),  # Gemini, CH2_4_FILLER_LINES.md
                {'heal': True}]),
            N('Reid', "Still, I'm feeling sharp. Come on—let's go sign in at the Loomhouse before Tamsin locks up for tea!"),
            MV('RB Reid', ['through_on', 'up', 'up', 'up', 'up', {'opacity': 0}]),
            SETV(2)]
    shut = [N('Road Warden', "The climb up Spinners' Rise onto the Hoar Road stays closed until you hold Briarwick's Badge."),
            N('Road Warden', "Weather turns ugly past Frostwick Pass—Tamsin won't sign off rookies who can't hold a line.")]
    opened = [N('Road Warden', 'Badge Two—nice work! Gate to Spinners\' Rise is open.'),
              N('Road Warden', "Pack something warm; travellers say a freak spring hailstorm's rolling down off Frostwick!")]
    through = [IF('$game_variables[102] < 3', [{'var': ['STORY_CHAPTER', 3]}])]
    b2 = {'comment': 'Condition: badges >= 2'}
    return ([ev('RB Loomhouse latch', (36, 13), page(latch, trigger='touch', through=True), page([], cond=AT(1), through=True)),
             ev('RB Reid', (36, 57), page(HIDE), page([], 'REID', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
             ev('RB Briarwick Kid 1', (35, 57), page(HIDE), page([], 'NPC 03', 'right', cond=AT(1)), page(HIDE, cond=AT(2))),
             ev('RB Briarwick Kid 2', (37, 57), page(HIDE), page([], 'NPC 08', 'left', cond=AT(1)), page(HIDE, cond=AT(2)))]
            + strips('RB Briarwick gate', [(x, 60) for x in range(33, 39)], AT(1), gate)
            + [ev('RB Hoar Road gate %d' % (i + 1), (51 + i, 1),
                  {'commands': shut, 'trigger': 'action', 'move': 'fixed', 'graphic': {'tile': 18119}},
                  page([b2] + through, trigger='touch', through=True)) for i in range(6)]
            + [ev('RB Road Warden', (57, 2), page(shut, 'trainer_GENTLEMAN', 'left'),
                  page([b2] + opened, 'trainer_GENTLEMAN', 'left'))])


# ---- 529: Tessa's Woodland Shrine (Tessa's section) ------------------------------------------------------------------
def shrine():
    back_to_lobby = [{'tone': [-255, -255, -255, 0, 20]}, {'wait': 24},
                     S('pf_interlude_end'),
                     {'transfer': {'map': 130, 'x': 9, 'y': 13, 'dir': 'up'}},
                     SETV(4),
                     {'wait': 10}, {'tone': [0, 0, 0, 0, 20]}]
    # Tessa comes in at the south path (17,28); the camera looks up the clearing at Ilana and Vex (17-20, 8-9), then back
    watch = [{'tone': [0, 0, 0, 0, 16]}, {'wait': 16}, S('pbScrollMapTo(18, 10, 4)'), {'wait': 8},
             P('ILANA', 'neutral', 'Reading holds steady at thirty-eight percent. Clean harmonic across the Insect Plate spur.'),
             P('VEX', 'angry', 'Great. Can we pack the noisy toys before some Gym brat wanders off the trail?'),
             P('ILANA', 'happy', "Patience, Vex. We're only testing the harmonic before the Lumen Exhibition pull."),
             N('Ilana', "Once Lumen's Zap Plate drops, nobody in Elowen will care about a dozen spooked moths."),
             P('VEX', 'smug', 'Whatever pays. Tell the patrols to sweep the lower bend—I smell wet boots.'),
             S('pbScrollMapToPlayer(4)'),
             P('TESSA', 'shocked', '...Lumen Exhibition? Zap Plate? What are they—'),
             P('TESSA', 'neutral', 'Two patrols on the bend. And a shipping crate sitting wide open by the east stone.'),
             N('Tessa', 'I can sneak past the sightlines and lift that ledger—or walk straight up and smash those cages myself.'),
             {'selfswitch': ['A', True]}]
    ledger = [P('TESSA', 'shocked', '...Wait. I know that crest.'),
              N('Tessa', "That's the Ecological Directorate seal. Director Orin Vey's own foundation."),
              N('Tessa', 'Signed for three resonance rigs—shipped straight to Lumen City.'),
              S('pf_choose(:tessa_ch2, :ledger)'),
              P('TESSA', 'serious', "Forget shouting at thugs in the dark. Paper doesn't lie."),
              N('Tessa', "Let's get back to Briarwick before they realize this page is gone.")] + back_to_lobby
    ambush = ([S('pfm_face("RB Trainer(3) Vex", :player) rescue nil'),
               P('TESSA', 'angry', "Hey! Turn those cages off! You're half-cooking every wild Pokémon in these woods!"),
               S('pfm_face("RB Ilana", :player) rescue nil'),
               P('ILANA', 'neutral', 'A circuit rookie off the beaten path. How tedious.'),
               N('Ilana', 'Keep her busy for five minutes, Vex. I have a ferry to catch before Lumen.'),
               SE('Cries/MILOTIC'),
               MV('RB Ilana', ['through_on', 'up', 'up', {'opacity': 0}]),
               P('VEX', 'smug', 'You heard the lady, red scarf. Hand over your badge clip, walk back to Briarwick, and forget you saw us.'),
               CH(["Stand your ground — smash the cages!",
                   "Back down and hand over your badge clip"],
                  [[N('Vex', "Suit yourself! Let's see how loud you talk once my crew's done with you!"),
                    S('pf_choose(:tessa_ch2, :ambush)'),
                    IF('setBattleRule("canLose"); TrainerBattle.start(:FIXER_VEX, "Vex", 1)',
                       [SE('Anim/Thunderbolt'),
                        P('VEX', 'angry', "Tch—brave. Stupid, but brave. We'll remember your face, red scarf!")],
                       [SE('Anim/Thunderbolt'),
                        P('VEX', 'smug', 'Ha! All mouth and no—hey! My rig! The cage blew!'),
                        P('VEX', 'angry', "Forget the kid, grab the broken coils before the Wardens hear!")]),
                    MV('RB Trainer(3) Vex', ['through_on', 'up', 'up', 'up', {'opacity': 0}]),
                    P('TESSA', 'serious', "...Tailored coat. Milotic. Lumen Exhibition."),
                    N('Tessa', "Fine. Remember my face all you want. I sure as hell won't forget yours.")] + back_to_lobby,
                   [P('TESSA', 'sad', "...Fine. Keep your rigs. Just let the wild Pokémon breathe."),
                    P('VEX', 'smug', "Smartest move a rookie's made all week. Take her clip, boys—and turn the cages up."),
                    S('pf_interlude_end'),
                    S('Prismfall.game_over(:GO_RB_SHRINE_SURRENDER)')]], cancel=0)])
    caught = [N('Patrol Scout', "Hey! We've got a snoop in the ferns! Boss!")] + ambush
    notice = [S('pbNoticePlayer(get_self)')]

    def scout(name, at, route):
        p = page(notice + caught, 'trainer_SCIENTIST', 'up', cond=AT(3), trigger='event_touch')
        p.update({'move': 'custom', 'route': route, 'freq': 3})
        return ev(name, at, page(HIDE), p, page(HIDE, cond=AT(4)))

    def spot(name, at, cmds):
        return ev(name, at, page([]), page(cmds, cond=AT(3), trigger='touch', through=True), page([], cond=AT(4)))

    leave = [P('TESSA', 'neutral', "Hold on—we're not leaving yet. Whatever's humming down here is right past that shrine."), BACK]  # Gemini, CH2_4_FILLER_LINES.md
    out = [SE('Door exit'), {'transfer': {'map': 524, 'x': 12, 'y': 7, 'dir': 'down'}}]
    return [ev('RB Shrine surveillance', (19, 27), page([], through=True),
               page(watch, cond=AT(3), trigger='autorun', through=True), page(HIDE, cond={'self': 'A'})),
            ev('RB Ilana', (17, 8), page(HIDE), page(ambush, 'ILANA', 'up', cond=AT(3)), page(HIDE, cond=AT(4))),
            ev('RB Trainer(3) Vex', (20, 9), page(HIDE),
               page(notice + ambush, 'VEX', 'down', cond=AT(3), trigger='event_touch'), page(HIDE, cond=AT(4))),
            scout('RB Trainer(4) Patrol Scout W', (8, 19), ['up 4', 'wait 50', 'down 4', 'wait 50']),
            scout('RB Trainer(4) Patrol Scout E', (27, 17), ['up 4', 'wait 50', 'down 4', 'wait 50']),
            spot('RB Shrine', (18, 7), ambush), spot('RB Cage West', (14, 8), ambush), spot('RB Cage East', (21, 8), ambush),
            spot('RB Ledger crate', (23, 10), ledger),
            ev('RB Back to Gossamer Wood W', (17, 29), page(out, trigger='touch', through=True),
               page(leave, cond=AT(3), trigger='touch', through=True), page(out, cond=AT(4), trigger='touch', through=True)),
            ev('RB Back to Gossamer Wood E', (18, 29), page(out, trigger='touch', through=True),
               page(leave, cond=AT(3), trigger='touch', through=True), page(out, cond=AT(4), trigger='touch', through=True))]


def main():
    SL.patch('541_grey_saltings.yaml', 541, saltings(), tag=TAG)
    SL.patch('552_dyers_ford.yaml', 552, ford(), tag=TAG)
    SL.patch('524_gossamer_wood.yaml', 524, wood(), tag=TAG)
    SL.patch('521_windfall_row.yaml', 521, windfall(), tag=TAG)
    SL.patch('120_briarwick.yaml', 120, briarwick(), tag=TAG)
    SL.patch('529_tessa_woodland_shrine.yaml', 529, shrine(), tag=TAG)
    print('story_reboot_ch2: Chapter 2 laid on 6 maps (130 / 131: gen_loomhouse.py)')


if __name__ == '__main__':
    main()
