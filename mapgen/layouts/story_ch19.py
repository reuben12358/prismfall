#!/usr/bin/env python3
"""layouts/story_ch19.py — Chapter 19 'Glass & Fire' (story/38_SCRIPT_CH19.md)

Replaces all 9 legacy conditionless placeholder NPCs with proper V140 (CH19_STEP 0 -> 13)
multi-page progression across Maps 460, 864, 474, 930, 926, 929, 928, 892, and 893:
  - Map 460 (Wyrmrest): Gate opening (0 -> 1), Sigrun 'Weighed' + CB_ILSA_SIGRUN_1 (1 -> 2),
                        Ashkaar Front Courier & Night Flight (4 -> 5)
  - Map 864 (Wyrmscar Rift): Sigrun Confession + Draco Brazier Oath (:ch19_oath & GO_LIARS_PYRE, S153, 2 -> 3)
                             + :neither Reshiram Rift awakening (10 -> 11)
  - Map 474 (Gym 18 Arena): Warden Sigrun Ashfall Dragon-Lord battle (3 -> 4, Badge 18, TM59)
  - Map 930 (Bone-Carters' Camp): Dry Tide War Council (:war_climax, 5 -> 6)
  - Map 926 (Glass Dunes): WAR-1 Beam Clash, Legend Boss (S154), Truce & 18-Badge Chord (6 -> 9)
  - Map 929 (Observers' Mesa): Dr. Quent telemetry calibration (9 -> 12)
  - Maps 928 & 892 (Command Pavilion / Dominar's Toll): Dominar Hrothgar (:ch19_dominar) & Armistice (:war_terms, 9 -> 12)
  - Map 893 (Coronation Road): Edda & Saltmere Road-Hand Crownhaven Approach (12 -> 13, V102 = 20)

Zero duplicate cast sprites, zero printed (parenthesized narration) boxes, zero meta level-number dialogue.
"""
import os
import sys
import yaml

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import storylayer as SL
from story_early import N, S, IF, CH, page, ev

TAG = 'ch19'
STEP = 'CH19_STEP'

FILES = {
    460: '460_wyrmrest.yaml',
    864: '864_wyrmscar_rift.yaml',
    474: '474_wyrmrest_gym_arena.yaml',
    930: '930_bone_carters_camp.yaml',
    926: '926_glass_dunes.yaml',
    929: '929_observers_mesa.yaml',
    928: '928_command_pavilion.yaml',
    892: '892_dominars_toll.yaml',
    893: '893_the_coronation_road.yaml',
}


def V(n, **kw):
    return dict({'var': [STEP, n]}, **kw)


def _at(e, x, y):
    e['at'] = [x, y]
    return e


def _remove_events(mid, names):
    spec_file = FILES[mid]
    path = os.path.join(SL.HERE, 'specs', spec_file)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    removed = 0
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid:
            continue
        evs = doc.get('events') or []
        kept = [e for e in evs if e.get('name') not in names]
        removed = len(evs) - len(kept)
        if removed:
            lines = chunk.split('\n')
            k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
            chunks[i] = SL._events_chunk(lines, k, kept, i == len(chunks) - 1)
            open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        break
    return removed


# =============================================================================================
# MAP 460 — WYRMREST CITADEL: GATE (0 -> 1), "WEIGHED" (1 -> 2), FRONT COURIER (4 -> 5)
# =============================================================================================
GATE_OPEN = [
    S('pbSEPlay("Anim/Wind1", 65, 95) rescue nil'),
    N('Gate-Guard', "Halt! By Dominar Hrothgar's war edict, Wyrmrest is barred to Meridian badge-cases!"),
    N('Gate-Guard', "Turn your heels back toward the lowlands, Zenith errand-runner!"),
    S('Pokemon.play_cry(:SALAMENCE) rescue nil'),
    '\\pf[SIGRUN,neutral]Sigrun: Open the arch.',
    N('Gate-Guard', "My lady, your father sealed the citadel at dawn—"),
    '\\pf[SIGRUN,angry]Sigrun: My father took three wings west to burn Ossaria\'s sand. He isn\'t standing on this wall. I am.',
    '\\pf[SIGRUN,neutral]Sigrun: Wyrmrest is the eighteenth gate. Dragons never let anything pass they haven\'t weighed themselves.',
    N('Sigrun', "I do the weighing here. Not Hrothgar. Open it before Salamence lands on your boots."),
    S('pbSEPlay("Door slide", 85, 65) rescue nil\npfm_shake(2, 10, 8)'),
    '\\pf[SIGRUN,neutral]Sigrun: Seventeen seals, and still walking upright. Better odds than half the riders my father drafted.',
    N('Sigrun', "You don't step into my Weighing Hall yet, kid. Meet me up on the parapet first — then walk Wyrmscar Rift and speak your mind over the white fire."),
    '\\pf[SIGRUN,deadpan]Sigrun: Tonight you sit down and eat warm flatbread — you look like a starving Trapinch\'s leftovers.',
    S('$game_variables[140] = 1 if $game_variables[140].to_i < 1\n$game_variables[102] = 19 if $game_variables[102].to_i < 19\n$game_map.need_refresh = true'),
]

GATE_AFTER = [
    N('Gate-Guard', "Lady Sigrun vouched for your passage through the Last Gate. Remember Ashkaar's law: say true or say nothing."),
]

WEIGHED_SCENE = [
    S('pfm_face("Sigrun on the Wall (Weighed & Hangout)", :player)'),
    '\\pf[SIGRUN,neutral,,Sigrun on the Wall (Weighed & Hangout)]Sigrun: Dragons don\'t let anyone past Wyrmrest they haven\'t weighed.',
    S('Pokemon.play_cry(:SALAMENCE) rescue nil\npbSEPlay("Player bump", 85, 75) rescue nil\npfm_shake(3, 14, 10)'),
    {'wait': 18},
    '\\pf[SIGRUN,deadpan,,Sigrun on the Wall (Weighed & Hangout)]Sigrun: He\'s weighing you.',
    CH(['Help.'], [[
        '\\pf[SIGRUN,deadpan,,Sigrun on the Wall (Weighed & Hangout)]Sigrun: It\'s a thorough process. Don\'t wriggle — he\'ll start over.',
    ]], cancel=1),
    {'wait': 16},
    '\\pf[SIGRUN,smug,,Sigrun on the Wall (Weighed & Hangout)]Sigrun: He says you\'re light. Says "eat flatbread." Never said that to a challenger before.',
    '\\pf[SIGRUN,neutral,,Sigrun on the Wall (Weighed & Hangout)]Sigrun: Neither have I, for what it\'s worth. Eat something warm tonight. Sleep — the Rift doesn\'t care if you\'re exhausted.',
    N('Sigrun', "I do, a little. Tell anyone and I'll drop you in the hot springs."),
    S('$game_variables[140] = 2 if $game_variables[140].to_i < 2\n$game_variables[102] = 19 if $game_variables[102].to_i < 19\n$game_map.need_refresh = true'),
]

ILSA_SIGRUN_FOLLOWUP = [
    S('pfm_face("Sigrun on the Wall (Weighed & Hangout)", :player)'),
    '\\pf[SIGRUN,neutral,,Sigrun on the Wall (Weighed & Hangout)]Sigrun: Quiet boots. Good habit — terrible for my blood pressure.',
    N('Sigrun', "Before you ask: courier from Lucent. Provost Ilsa Marr."),
    '\\pf[SIGRUN,sad,,Sigrun on the Wall (Weighed & Hangout)]Sigrun: Back in Lucent\'s hallway after the Tribunal, she pinned me to a pillar with her eyes and told me: "He taught you how to hold a Dragon; he taught me how to shut a door."',
    N('Sigrun', "Didn't even blink when she said it. I've taken Dragon Claws to the ribs that left cleaner bruises."),
    '\\pf[SIGRUN,neutral,,Sigrun on the Wall (Weighed & Hangout)]Sigrun: Today she sends two lines by Corviknight express — reads like a tax invoice:',
    N('Sigrun', '"If you fly into your father\'s war, bring yourself back whole. He doesn\'t have enough left to lose you too."'),
    '\\pf[SIGRUN,deadpan,,Sigrun on the Wall (Weighed & Hangout)]Sigrun: Valen\'s daughter writes like an accounting ledger and swings like a Hatterene... and somehow she still makes me feel like the reckless younger sister.',
    N('Sigrun', "Meet me down in Wyrmscar Rift by the white fire, \\PN. Don't mention I read it twice."),
]

SIGRUN_WALL_PAGES = [
    page(WEIGHED_SCENE, 'SIGRUN', 'down'),
    page(ILSA_SIGRUN_FOLLOWUP, 'SIGRUN', 'down', cond=V(2)),
    page([
        S('pfm_face("Sigrun on the Wall (Weighed & Hangout)", :player)'),
        '\\pf[SIGRUN,neutral,,Sigrun on the Wall (Weighed & Hangout)]Sigrun: Your oath held clean over the white fire. Step into the Weighing Hall and earn the eighteenth seal.',
    ], 'SIGRUN', 'down', cond=V(3)),
    page([
        S('pfm_face("Sigrun on the Wall (Weighed & Hangout)", :player)'),
        '\\pf[SIGRUN,angry,,Sigrun on the Wall (Weighed & Hangout)]Sigrun: An Ashkaar rider just skidded into the square from the western dunes. Go hear his dispatch — fast!',
    ], 'SIGRUN', 'down', cond=V(4)),
    page([], cond=V(5), through=True),
    page([
        S('pfm_face("Sigrun on the Wall (Weighed & Hangout)", :player)'),
        '\\pf[SIGRUN,happy,,Sigrun on the Wall (Weighed & Hangout)]Sigrun: Eighteen seals and a truce on the glass. Take the Rainbow Scar north to Crownhaven — I\'ll see you under the lamps.',
    ], 'SIGRUN', 'down', cond=V(12)),
]

COURIER_DISPATCH = [
    S('Pokemon.play_cry(:FLYGON) rescue nil\npbSEPlay("Player bump", 75, 95) rescue nil'),
    N('Ashkaar Rider', "Lady Sigrun! Western dunes — the Truce Line just broke!"),
    IF('(pf_choice(:war_legend) != :neither)', [
        N('Ashkaar Rider', "Kyogre tore clean out of Lake Rime's Ice Vault before sundown!"),
        N('Ashkaar Rider', "It's dragging a whole grey shelf of the Northern Sea straight across the Rimed Sands!"),
        N('Ashkaar Rider', "And Dominar Hrothgar marched out of Siege Camp carrying Brann's Light Stone on his saddle!"),
        N('Ashkaar Rider', 'He shouted to the wings: "If truth\'s white fire won\'t ride to me, I\'ll carry it into the tide myself!"'),
    ], [
        N('Ashkaar Rider', "Both hosts broke camp at dusk onto the open Rimed Sands!"),
        N('Ashkaar Rider', "Isenmar's Mamoswine glacier-sledges and Ashkaar's dragon-wings collide at first light — with two thousand refugees still pinned along the Dry Tide!"),
    ]),
    S('Pokemon.play_cry(:SALAMENCE) rescue nil'),
    '\\pf[SIGRUN,angry]Sigrun: Get that Flygon to the warm spring and pull every healer off roost duty!',
    '\\pf[SIGRUN,neutral]Sigrun: Climb on, eighteen-sealer!',
    N('Sigrun', "You swore your truth by Ashkaar's fire. Now let's prove what it's worth in the open!"),
    S('$game_variables[140] = 5 if $game_variables[140].to_i < 5\n$game_map.need_refresh = true'),
    N('Ashkaar Rider', "Lady Sigrun is already banking west toward the Bone-Carters' Camp on the Dry Tide!"),
]

COURIER_AFTER = [
    N('Ashkaar Rider', "Lady Sigrun is holding the ridge at the Bone-Carters' Camp on the Dry Tide. Fly west before the vanguard charges!"),
]


def events_460():
    return [
        _at(ev('Ch19: Front Courier (Night Flight to Dry Tide)',
               page([], through=True),
               page(COURIER_DISPATCH, 'trainer_ASHKAAR_EMBER_RIDER', 'down', cond=V(4)),
               page(COURIER_AFTER, 'trainer_ASHKAAR_EMBER_RIDER', 'down', cond=V(5)),
               page([], cond=V(10), through=True)), 40, 34),
    ]


# =============================================================================================
# MAP 864 — WYRMSCAR RIFT: CONFESSION & DRACO BRAZIER OATH (2 -> 3, S153) + :neither RESHIRAM
# =============================================================================================
RIFT_OATH_SCRIPT = r'''
pfm_face("Sigrun at Rift Overlook", :player) if defined?(pfm_face)
pf_story_cg("cg_ch19_draco_brazier_oath") if defined?(Prismfall::StoryCG)
pbSEPlay("Anim/Wind1", 60, 90) rescue nil
pbMessage(_INTL("\\pf[SIGRUN,neutral,,Sigrun at Rift Overlook]Sigrun: Sovereign Valen started training me to be his heir the summer I turned twenty-two. Did anyone tell you that?"))
pbMessage(_INTL("Sigrun: Six years of drills on Crownhaven's windward wall. Every morning before dawn, my knuckles splitting while he taught me how to stay standing when a whole council screams at you."))
pbMessage(_INTL("Sigrun: I was going to wear that Crown. I had already picked which coat I'd bury my dragonhide under."))
pbMessage(_INTL("\\pf[SIGRUN,sad,,Sigrun at Rift Overlook]Sigrun: Then two winters ago he stripped off his left glove in front of me, showed me the crystal creeping past his elbow, and told me my body would crack before the first decade was out."))
pbMessage(_INTL("Sigrun: And do you know the first thing I felt, \\PN? Not grief. Not fury at Ilsa's father for lying to the continent."))
pbMessage(_INTL("\\pf[SIGRUN,angry,,Sigrun at Rift Overlook]Sigrun: Relief. Warm, cowardly relief straight down to my boots."))
pbMessage(_INTL("\\pf[SIGRUN,sad,,Sigrun at Rift Overlook]Sigrun: For two whole years I watched Valen scour every port and census roll looking for an Unimprinted child — and I kept my mouth shut because if he found you, it meant not me."))
pbMessage(_INTL("\\pf[SIGRUN,neutral,,Sigrun at Rift Overlook]Sigrun: I owed you that ugly little truth before you stand over Ashkaar's fire and swear yours."))
pbMessage(_INTL("Sigrun: No speeches, no Accord polish. Say aloud what you mean to do with the Plates at Crownhaven."))
pbMessage(_INTL("Sigrun: In Ashkaar, the white fire is our oldest court. Reshiram's breath doesn't care how noble your voice sounds — it only knows whether your chest believes your tongue."))
can_ruin = (pf_cond("resonance <= -2") rescue false)
done_oath = false
until done_oath
  opts = [
    _INTL("\"I'm going to give them back.\""),
    _INTL("\"I'm going to keep them safe, whatever it costs.\""),
    _INTL("\"I'm going to find out with my eyes open.\"")
  ]
  opts << _INTL("\"I'm going to end it. All of it.\"") if can_ruin
  opts << _INTL("\"Whatever you want to hear.\"")
  ch = pbMessage(_INTL("Speak your oath over the white fire:"), opts, 3)
  liar_idx = opts.length - 1
  if ch == 0
    pf_choose(:ch19_oath, :return) if defined?(pf_choose)
    pbMessage(_INTL("\\pf[PLAYER,neutral]\\PN: I'm going to give them back. All eighteen of them."))
    done_oath = true
  elsif ch == 1
    pf_choose(:ch19_oath, :keep) if defined?(pf_choose)
    pbMessage(_INTL("\\pf[PLAYER,neutral]\\PN: I'm going to keep them safe, whatever it costs."))
    done_oath = true
  elsif ch == 2
    pf_choose(:ch19_oath, :open) if defined?(pf_choose)
    pbMessage(_INTL("\\pf[PLAYER,neutral]\\PN: I don't know the ending yet — I'm going to find out with my eyes open."))
    done_oath = true
  elsif can_ruin && ch == 3
    pf_choose(:ch19_oath, :ruin) if defined?(pf_choose)
    pbMessage(_INTL("\\pf[PLAYER,angry]\\PN: I'm going to end it. All of it."))
    pbMessage(_INTL("\\pf[SIGRUN,shocked,,Sigrun at Rift Overlook]Sigrun: ...The fire didn't snap red. You meant every cold word of that."))
    pbMessage(_INTL("\\pf[SIGRUN,neutral,,Sigrun at Rift Overlook]Sigrun: Fine. Walk back up to my Weighing Hall. Let's see how heavy an oath like that is."))
    done_oath = true
  elsif ch == liar_idx
    pbMessage(_INTL("\\pf[PLAYER,neutral]\\PN: Whatever you want to hear."))
    pbSEPlay("Anim/Fire4", 95, 70) rescue nil
    $game_screen.start_flash(Color.new(255, 60, 40, 180), 18) rescue nil
    $game_screen.start_shake(5, 16, 18) rescue nil
    pbMessage(_INTL("\\pf[SIGRUN,shocked,,Sigrun at Rift Overlook]Sigrun: Take that back! Right now — you idiot, the fire heard you!"))
    Prismfall.checkpoint(false) if defined?(Prismfall) && Prismfall.respond_to?(:checkpoint)
    pf_warn("The white flame has turned crimson. Ashkaar burns liars.") if defined?(pf_warn)
    pbMessage(_INTL("\\pf[SIGRUN,angry,,Sigrun at Rift Overlook]Sigrun: Say true, or shut your mouth!"))
    recant = pbMessage(_INTL("The crimson fire roars across the brazier!"), [_INTL("Take it back."), _INTL("I said what I said.")], 1)
    if recant == 0
      pbSEPlay("Anim/Wind1", 60, 110) rescue nil
      pbMessage(_INTL("\\pf[SIGRUN,neutral,,Sigrun at Rift Overlook]Sigrun: ...Good. Shake off the soot and try again. Speak like it's listening, because it is."))
    else
      pbMessage(_INTL("\\pf[PLAYER,neutral]\\PN: I said what I said."))
      Pokemon.play_cry(:RESHIRAM) rescue nil
      pbSEPlay("Anim/Fire4", 100, 60) rescue nil
      $game_screen.start_flash(Color.new(255, 90, 60, 230), 24) rescue nil
      Prismfall.game_over(:GO_LIARS_PYRE)
      done_oath = true
    end
  end
end
if $game_switches
  pbSEPlay("Anim/Fire1", 70, 115) rescue nil
  $game_screen.start_flash(Color.new(255, 250, 230, 160), 20) rescue nil
  if (pf_choice(:ch19_oath) rescue nil) != :ruin
    pbMessage(_INTL("\\pf[SIGRUN,neutral,,Sigrun at Rift Overlook]Sigrun: ...It heard you. Clean through the bone."))
    pbMessage(_INTL("\\pf[SIGRUN,smug,,Sigrun at Rift Overlook]Sigrun: Come up to the Weighing Hall, seventeen-sealer. Earn the last badge before the whole western horizon catches fire."))
  end
  $game_switches[153] = true
  $game_switches[709] = true
  $game_variables[140] = 3 if $game_variables[140].to_i < 3
  $game_map.need_refresh = true
end
'''.strip()

RIFT_NEITHER_RESHIRAM = [
    S('pfm_face("Sigrun at Rift Overlook", :player)'),
    IF('!$game_switches[154]', [
        '\\pf[SIGRUN,neutral,,Sigrun at Rift Overlook]Sigrun: You kept both legends off Ossaria\'s sand — and Brann\'s Light Stone followed your oath straight back into the Rift.',
        S('Pokemon.play_cry(:RESHIRAM) rescue nil\npfm_flash(255, 250, 235, 18, 200)'),
        '\\pf[SIGRUN,angry,,Sigrun at Rift Overlook]Sigrun: Stand firm, eighteen-sealer! The Dragon of Truth wants to weigh you itself!',
        S('pf_won = if defined?(Prismfall::Bosses) && Prismfall::Bosses.exists?(:RESHIRAM_WYRMREST)\n  Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)\nelse\n  setBattleRule("field", :DRAGONS_DEN)\n  setBattleRule("cannotRun")\n  WildBattle.start(:RESHIRAM, 92)\nend\n$game_switches[154] = true if pf_won'),
        S('Pokemon.play_cry(:RESHIRAM) rescue nil'),
        '\\pf[SIGRUN,sad,,Sigrun at Rift Overlook]Sigrun: ...It answered the truth you spoke over the brazier.',
        '\\pf[SIGRUN,happy,,Sigrun at Rift Overlook]Sigrun: Guess I owe you a flight to Crownhaven, eighteen-sealer. Don\'t make me regret voting for you.',
        S('$game_variables[140] = 12 if $game_variables[140].to_i < 12\n$game_map.need_refresh = true'),
    ], [
        '\\pf[SIGRUN,happy,,Sigrun at Rift Overlook]Sigrun: Reshiram already banked north for Crownhaven. Walk the Rainbow Scar — I\'ll meet you at the Festival.',
    ]),
]

RIFT_SIGRUN_PAGES = [
    page([
        S('pfm_face("Sigrun at Rift Overlook", :player)'),
        '\\pf[SIGRUN,neutral,,Sigrun at Rift Overlook]Sigrun: Let my Salamence weigh you on Wyrmrest\'s parapet first, kid. Then come back down to the white fire.',
    ], 'SIGRUN', 'left'),
    page([S(RIFT_OATH_SCRIPT)], 'SIGRUN', 'left', cond=V(2)),
    page([
        S('pfm_face("Sigrun at Rift Overlook", :player)'),
        '\\pf[SIGRUN,smug,,Sigrun at Rift Overlook]Sigrun: The Weighing Hall stands open in Wyrmrest. Come earn the eighteenth seal.',
    ], 'SIGRUN', 'left', cond=V(3)),
    page([], cond=V(4), through=True),
    page(RIFT_NEITHER_RESHIRAM, 'SIGRUN', 'left', cond=V(10)),
    page([], cond=V(12), through=True),
]


# =============================================================================================
# MAP 474 — GYM 18 SIGRUN ARENA (3 -> 4, BADGE 18, TM59 — ZERO META LEVEL NUMBERS!)
# =============================================================================================
SIGRUN_GYM_FIGHT = [
    S('pfm_face("Warden Sigrun Ashfall", :player)'),
    IF('!$game_switches[153]', [
        '\\pf[SIGRUN,neutral,,Warden Sigrun Ashfall]Sigrun: You haven\'t stood before the white fire in Wyrmscar Rift yet — but the Weighing Hall never turns away a challenger who crossed its scales.',
    ]),
    '\\pf[SIGRUN,neutral,,Warden Sigrun Ashfall]Sigrun: Seventeen Wardens put their seals on your hip — Kaito\'s promise, Dorian\'s stage, Juno\'s garden, Celestine\'s song.',
    N('Sigrun', "Now comes the part where we find out if those eighteen seals hold when the roof rips off the sky!"),
    '\\pf[SIGRUN,angry,,Warden Sigrun Ashfall]Sigrun: I held back for two years waiting to see if Valen was right about you! Not one inch today!',
    N('Sigrun', "Show me you can stand upright when a dragon stops playing polite!"),
    IF('(Prismfall.gym_battle(18) ? true : false)', [
        S('Pokemon.play_cry(:SALAMENCE) rescue nil'),
        {'wait': 16},
        '\\pf[SIGRUN,happy,,Warden Sigrun Ashfall]Sigrun: Ha! There it is! You didn\'t budge a single inch!',
        N('Sigrun', "Eighteen seals, \\PN! Every last road in Velmora walked and earned!"),
        '\\pf[SIGRUN,neutral,,Warden Sigrun Ashfall]Sigrun: Take the Drake Seal. You\'ve got your ticket to Crownhaven\'s Ring — and for the record, Valen was right about you.',
        S('Prismfall.award_badge(18) if defined?(Prismfall) && Prismfall.respond_to?(:award_badge)'),
        S('pbReceiveItem(:TM59)'),
        S('$game_variables[140] = 4 if $game_variables[140].to_i < 4\n$game_map.need_refresh = true'),
        {'selfswitch': ['A', True]},
    ]),
]

SIGRUN_GYM_PAGES = [
    page(SIGRUN_GYM_FIGHT, 'SIGRUN', 'down'),
    page([
        S('pfm_face("Warden Sigrun Ashfall", :player)'),
        '\\pf[SIGRUN,neutral,,Warden Sigrun Ashfall]Sigrun: Step back outside Wyrmrest\'s gate — word from the western dunes is riding in fast.',
    ], 'SIGRUN', 'down', cond={'self': 'A'}),
    page([
        S('pfm_face("Warden Sigrun Ashfall", :player)'),
        '\\pf[SIGRUN,happy,,Warden Sigrun Ashfall]Sigrun: Eighteen seals, and the case sings true. Take the northwest arch through the Rainbow Scar to Crownhaven — I\'ll meet you at the Festival.',
    ], 'SIGRUN', 'down', cond=V(12)),
]


# =============================================================================================
# MAP 930 — BONE-CARTERS' CAMP ON THE DRY TIDE (:war_climax, 5 -> 6)
# =============================================================================================
DRY_TIDE_COUNCIL = [
    S('pfm_face("Ch19: Dry Tide War Council", :player)'),
    N('Elder Ossa', "Two foreign kings leased our sand, dug trenches through our ancestors' graves, and left Ossarian tents caught in the middle."),
    N('Elder Ossa', "The Bone-Carters bury whoever falls on this plain, dragonhide or fur."),
    N('Elder Ossa', "Today I would greatly prefer writing fewer names in the ledger, child."),
    '\\pf[SIGRUN,neutral,,Ch19: Dry Tide War Council]Sigrun: Look down there, \\PN. Those are my cousins on those Flygon. My father\'s wing.',
    N('Sigrun', "I am Ashkaar — I fly with my blood unless you give me a better line to hold."),
    '\\pf[SIGRUN,sad,,Ch19: Dry Tide War Council]Sigrun: Give me a reason, Champion of Eighteen. Tell me where we stand.',
    CH(['Stand between both hosts.', "Back Ashkaar's Dragon-Wings.", "Back Isenmar's Glacier-Hosts."], [
        [
            S('pf_choose(:war_climax, :stand_between)'),
            '\\pf[PLAYER,neutral]\\PN: Neither banner. We stand in the middle and hold both lines off the tents.',
            '\\pf[SIGRUN,shocked,,Ch19: Dry Tide War Council]Sigrun: ...Between a glacier charge and thirty dragons?',
            S('Pokemon.play_cry(:SALAMENCE) rescue nil'),
            '\\pf[SIGRUN,neutral,,Ch19: Dry Tide War Council]Sigrun: Fine. Most reckless thing anyone\'s asked me all year.',
            N('Sigrun', "Then I stand in the middle right beside you. Let Father disown me in front of both armies."),
        ],
        [
            S('pf_choose(:war_climax, :back_ashkaar)'),
            '\\pf[SIGRUN,neutral,,Ch19: Dry Tide War Council]Sigrun: Then fly on my wing and break Isenmar\'s frost-horns fast — fewer dead if it ends quick. Stay close.',
        ],
        [
            S('pf_choose(:war_climax, :back_isenmar)'),
            '\\pf[SIGRUN,sad,,Ch19: Dry Tide War Council]Sigrun: ...I won\'t lie and say that doesn\'t sting.',
            N('Sigrun', "Go down to Marisol's line, then. If we meet across the glass — we meet honest."),
        ],
    ], cancel=1),
    S('$game_variables[140] = 6 if $game_variables[140].to_i < 6\n$game_map.need_refresh = true'),
]


def events_930():
    return [
        _at(ev('Ch19: Dry Tide War Council',
               page([], through=True),
               page(DRY_TIDE_COUNCIL, 'SIGRUN', 'down', cond=V(5)),
               page([
                   '\\pf[SIGRUN,neutral,,Ch19: Dry Tide War Council]Sigrun: The Glass Dunes lie ahead across the Steamline. Hold your nerve when the beams lock!',
               ], 'SIGRUN', 'down', cond=V(6)),
               page([], cond=V(9), through=True)), 22, 16),
    ]


# =============================================================================================
# MAP 926 — BATTLE OF THE GLASS DUNES (WAR-1, S154, TRUCE & 18-BADGE CHORD, 6 -> 9)
# =============================================================================================
GLASS_DUNES_CLIMAX = [
    S('pfm_face("Ch19: Glass Dunes WAR-1 Climax", :player)'),
    '\\pf[SIGRUN,angry,,Ch19: Glass Dunes WAR-1 Climax]Sigrun: Up on the ridge — both hosts are locking across the sand! Hold your ground!',
    S('pfm_cutscene(:WAR_CLIMAX) if defined?(pfm_cutscene)'),
    IF('(pf_choice(:war_legend) != :neither && !$game_switches[154])', [
        IF('(pf_choice(:war_climax) == :back_ashkaar)', [
            S('Pokemon.play_cry(:KYOGRE) rescue nil'),
            S('if defined?(Prismfall::Bosses) && Prismfall::Bosses.exists?(:KYOGRE_GLASS_DUNES)\n  Prismfall::Bosses.wild_battle(:KYOGRE_GLASS_DUNES)\nelse\n  setBattleRule("field", :WATER_SURFACE)\n  setBattleRule("cannotRun")\n  WildBattle.start(:KYOGRE, 92)\nend\n$game_switches[154] = true'),
        ], [
            S('Pokemon.play_cry(:RESHIRAM) rescue nil'),
            S('if defined?(Prismfall::Bosses) && Prismfall::Bosses.exists?(:RESHIRAM_GLASS_DUNES)\n  Prismfall::Bosses.wild_battle(:RESHIRAM_GLASS_DUNES)\nelse\n  setBattleRule("field", :GLASS_DUNES)\n  setBattleRule("cannotRun")\n  WildBattle.start(:RESHIRAM, 92)\nend\n$game_switches[154] = true'),
        ]),
    ]),
    '\\pf[SIGRUN,neutral,,Ch19: Glass Dunes WAR-1 Climax]Sigrun: Enough! Every rider, hold formation!',
    N('Sigrun', "Look down at the glass under your boots! Nobody won a single inch this morning that the dead would bother to claim!"),
    IF('(pf_choice(:war_prisoner) != :leave)', [
        '\\pf[ANJA,angry]Anja: She\'s right — and it hurts my northern teeth to admit an Ashkaar dragon-lord beat me to saying it!',
        '\\pf[ANJA,neutral]Anja: Settle this at Crownhaven! By the Champion\'s Boon! Both crowns, one table, zero dead kids on Ossarian sand!',
        N('Anja', "And I'll count the Accord votes myself. You all know I'm good at counting."),
    ], [
        '\\pf[MARISOL,angry]Marisol: She\'s right! Hold your frost-horns, Isenmar!',
        '\\pf[MARISOL,sad]Marisol: Settle it at Crownhaven by the Boon — I\'m sick to death of burying Ebbmouth sailors in a desert they never asked to see!',
    ]),
    S('pbSEPlay("Glitch Tear Static", 65, 90) rescue nil'),
    {'wait': 14},
    '\\pf[LARCH,angry]Larch: Child! \\PN — drop everything and look up at the sandstone mesa behind Ashkaar\'s camp!',
    '\\pf[QUENT,happy]Quent: Oh, magnificent! Peak dual-legend resonance right over eighteen seals — simply lovely!',
    '\\pf[LARCH,angry]Larch: Do you see those tripods?! That wasn\'t a battle to Aurelian Voss!',
    N('Larch', "He sold Synchro-Collars to both camps just to run a live stress-calibration on your badge case!"),
    # THE 18-BADGE CHORD
    S('pbSEPlay("PF_Badge_Chord_18", 95, 100) rescue nil\npfm_flash(255, 245, 210, 24, 200)'),
    {'wait': 36},
    IF('(pf_choice(:ch14_telemetry) == :sabotage)', [
        '\\pf[LARCH,happy]Larch: ...HA! He bought it! Every single one of those eighteen tones went straight up to his ship a quarter-tone flat!',
        N('Larch', "Aurelian just tuned every lock in Crownhaven's Prism Arena to a wrong note! Bless your steady hands, child!"),
    ], [
        IF('(pf_choice(:ch14_telemetry) == :destroy)', [
            '\\pf[LARCH,happy]Larch: Clean air! Not a whisper went up to that ship! Come north, \\PN — Crownhaven is waiting!',
        ], [
            '\\pf[LARCH,sad]Larch: Blast it — his receiver caught every single note clean! Be ready when you hit the caldera!',
        ]),
    ]),
    '\\pf[SIGRUN,sad,,Ch19: Glass Dunes WAR-1 Climax]Sigrun: Both lines lowered their banners. The truce holds — meet my father at the Command Pavilion or Dominar\'s Toll before Meridian spins the story.',
    S('$game_variables[140] = 9 if $game_variables[140].to_i < 9\n$game_variables[122] = 4 if $game_variables[122].to_i < 4\n$game_map.need_refresh = true'),
]


def events_926():
    return [
        _at(ev('Ch19: Glass Dunes WAR-1 Climax',
               page([], through=True),
               page(GLASS_DUNES_CLIMAX, 'SIGRUN', 'down', cond=V(6)),
               page([
                   '\\pf[SIGRUN,neutral,,Ch19: Glass Dunes WAR-1 Climax]Sigrun: The truce holds on the glass. Meet Dominar Hrothgar at his Command Pavilion or at Dominar\'s Toll.',
               ], 'SIGRUN', 'down', cond=V(9)),
               page([], cond=V(12), through=True),
               page([], cond={'switch': 'RUIN_ROUTE_ACTIVE'}, through=True)), 30, 24),
    ]


# =============================================================================================
# MAP 929 — OBSERVERS' MESA: DR. QUENT TELEMETRY
# =============================================================================================
QUENT_PAGES = [
    page([
        '\\pf[QUENT,neutral,,Dr. Quent]Dr. Quent: Don\'t touch the dials. Meridian\'s lenses are calibrated straight down onto the basin.',
    ], 'QUENT', 'down'),
    page([
        '\\pf[QUENT,happy,,Dr. Quent]Dr. Quent: Oh, magnificent! Peak dual-legend resonance right over eighteen seals — simply lovely!',
        N('Dr. Quent', "A battle? To you. To the Engine it was a calibration. A very good one. Pack the lenses, Tobin — Crownhaven awaits!"),
        {'selfswitch': ['A', True]},
    ], 'QUENT', 'down', cond=V(9)),
    page([], cond=V(9, self='A'), through=True),
    page([], cond=V(12), through=True),
]


# =============================================================================================
# MAPS 928 & 892 — DOMINAR HROTHGAR PETITION (:ch19_dominar) & ARMISTICE (:war_terms) (9 -> 12)
# =============================================================================================
DOMINAR_ARMISTICE_SCRIPT = r'''
pbMessage(_INTL("\\pf[HROTHGAR,neutral]Dominar Hrothgar: My own daughter flew a fifteen-year-old outsider straight down into the throat of my war — and somehow neither of you burned."))
pbMessage(_INTL("Dominar Hrothgar: Speak plainly, Unimprinted. The white fire is lit on my table; waste my time with Accord politeness and I'll toss you out the flap."))
pbMessage(_INTL("\\pf[HROTHGAR,angry]Dominar Hrothgar: Aurelian Voss leased Ossaria's sand behind my back, sold collared rigs to Eirik's sledges AND my own quartermasters, and sat on a hill taking notes while our riders bled!"))
pbMessage(_INTL("Dominar Hrothgar: Give me one honest reason why Ashkaar's wings should fly FOR Crownhaven instead of flying straight over Zenith and turning Meridian Spire to slag!"))
swayed = ((pf_choice(:ch8_lightstone) == :wyrmrest && ($game_switches[144] || $game_switches[131])) || ((pf_bond(:SIGRUN) rescue 0) >= 4)) rescue true
if swayed
  pbMessage(_INTL("\\pf[SIGRUN,neutral]Sigrun: Because burning Zenith's foundry workers won't unchain a single dragon, Father."))
  pbMessage(_INTL("Sigrun: I weighed them in Wyrmrest. I stood with them on the glass. They are true. Fly north."))
  pbMessage(_INTL("\\pf[HROTHGAR,neutral]Dominar Hrothgar: ...When did you learn to look at me like your mother did?"))
  pbMessage(_INTL("\\pf[HROTHGAR,angry]Dominar Hrothgar: Hear me, Unimprinted: if a merchant-lord means to put a god in Meridian chains at Crownhaven, then dragons break chains!"))
  pbMessage(_INTL("Dominar Hrothgar: Not for Valen. Not for Hollis's clerks. For the white fire — my wings fly north!"))
  pf_choose(:ch19_dominar, :swayed) if defined?(pf_choose)
else
  pbMessage(_INTL("\\pf[HROTHGAR,neutral]Dominar Hrothgar: Bold words, kid — and clean over the flame. Still, my riders have bled enough for southern politics. After the truce, Ashkaar flies home."))
  pf_choose(:ch19_dominar, :failed) if defined?(pf_choose)
end
pbMessage(_INTL("\\pf[KASSAN,smug]Prince-Elector Kassan: Don't mind me, gentlemen! Carry on glaring — I simply thought I'd mention that nobody signs an armistice over my freshly glassed desert without checking my rental invoice first."))
pbMessage(_INTL("Thane Eirik: Stay out of northern honor, Kassan! Unimprinted — you tipped the plain. Name the armistice terms!"))
terms = pbMessage(_INTL("Name your terms for the armistice:"), [
  _INTL("Mercy — both hosts vacate Ossaria cleanly with zero tributes."),
  _INTL("Reparations — rebuild Duneholt's caravans and burned wells."),
  _INTL("Occupation — let the victor garrison the western dunes.")
], 1)
if terms == 0
  pf_choose(:war_terms, :mercy) if defined?(pf_choose)
  pbMessage(_INTL("\\pf[HROTHGAR,neutral]Dominar Hrothgar: Clean terms over white fire. Ashkaar and Isenmar sign. The Pilgrim Road to Crownhaven is open."))
elsif terms == 1
  pf_choose(:war_terms, :reparations) if defined?(pf_choose)
  pbMessage(_INTL("\\pf[KASSAN,happy]Prince-Elector Kassan: Now THAT is statesmanship! Both crowns sign the ledger. The Pilgrim Road is yours."))
else
  pf_choose(:war_terms, :occupation) if defined?(pf_choose)
  pbMessage(_INTL("\\pf[HROTHGAR,angry]Dominar Hrothgar: Iron terms. Neither crown smiles, yet neither draws steel. Ride north to Crownhaven."))
end
if !$game_switches[154] && (pf_choice(:war_legend) == :neither rescue false)
  pbMessage(_INTL("\\pf[SIGRUN,neutral]Sigrun: Before you climb to Crownhaven, Brann's Light Stone is stirring back inside Wyrmscar Rift — Reshiram wants to weigh your oath in person."))
  $game_variables[140] = 10 if $game_variables[140].to_i < 10
else
  Pokemon.play_cry(:RESHIRAM) rescue nil
  pbMessage(_INTL("\\pf[SIGRUN,sad]Sigrun: ...It answered the truth you spoke over the brazier."))
  pbMessage(_INTL("\\pf[SIGRUN,happy]Sigrun: Guess I owe you a flight to Crownhaven, eighteen-sealer. Don't make me regret voting for you."))
  $game_variables[140] = 12 if $game_variables[140].to_i < 12
end
$game_map.need_refresh = true
'''.strip()

HROTHGAR_928_PAGES = [
    page([
        '\\pf[HROTHGAR,neutral,,Dominar Hrothgar]Dominar Hrothgar: Speak plainly. The brazier is lit. In this tent a lie is a death sentence, and I have signed eleven.',
    ], 'HROTHGAR', 'down'),
    page([S(DOMINAR_ARMISTICE_SCRIPT)], 'HROTHGAR', 'down', cond=V(9)),
    page([
        '\\pf[HROTHGAR,neutral,,Dominar Hrothgar]Dominar Hrothgar: The armistice is sealed. Take the Pilgrim Road north to Crownhaven.',
    ], 'HROTHGAR', 'down', cond=V(10)),
]


def events_892():
    return [
        _at(ev('Ch19: Dominar Petition & Armistice',
               page([], through=True),
               page([S(DOMINAR_ARMISTICE_SCRIPT)], 'HROTHGAR', 'down', cond=V(9)),
               page([], cond=V(10), through=True)), 48, 31),
    ]


# =============================================================================================
# MAP 893 — CORONATION ROAD: CROWNHAVEN APPROACH (12 -> 13, V102 = 20)
# =============================================================================================
APPROACH_SCENE = [
    S('pfm_face("Ch19: Crownhaven Approach Herald", :player)'),
    N('Saltmere Road-Hand', "Nothing to see here, champion! Just... uh... completely Accord-approved festival drapery! Master Dorian says meet him in Basilica Square on Day Five — and bring tissues!"),
    '\\pf[EDDA,happy,,Ch19: Crownhaven Approach Herald]Edda: Ha! Dorian\'s about to give Chancellor Hollis an aneurysm in front of forty thousand people, and I\'ve got front-row seats!',
    '\\pf[EDDA,neutral,,Ch19: Crownhaven Approach Herald]Edda: Sit down a minute, sprog. You didn\'t think I\'d miss watching you climb the last stair, did you?',
    N('Edda', "Got a very long-odds bet riding on you walking back off that mountain on your own two feet. Drink your soup — Crownhaven's air is thin."),
    S('$game_variables[140] = 13\n$game_variables[102] = 20 if $game_variables[102].to_i < 20\nPrismfall::Festival.start if defined?(Prismfall::Festival) && !Prismfall::Festival.started?\nPrismfall::Festival.set_day(0) if defined?(Prismfall::Festival)\npf_chapter_card(20) if defined?(pf_chapter_card)\n$game_map.need_refresh = true'),
]


def events_893():
    return [
        _at(ev('Ch19: Crownhaven Approach Herald',
               page([], through=True),
               page(APPROACH_SCENE, 'EDDA', 'down', cond=V(12)),
               page([
                   '\\pf[EDDA,happy,,Ch19: Crownhaven Approach Herald]Edda: Crownhaven\'s Eighteen Gates stand wide north of here, sprog. Go show \'em how a ferry kid walks.',
               ], 'EDDA', 'down', cond=V(13))), 52, 27),
    ]


def apply():
    # Remove all redundant conditionless legacy placeholder clones
    r460 = _remove_events(460, {'Ch19: Sigrun on the Wall (Weighed)'})
    r864 = _remove_events(864, {'Ch19: Draco Brazier Oath'})
    r474 = _remove_events(474, {'Ch19: Sigrun Story Checkpoint'})
    r929 = _remove_events(929, {'Ch19: Observers Mesa Telemetry'})

    # Patch canon actors on 460, 864, 474, 929, 928
    SL.set_pages(FILES[460], 460, 'Gate-Guard Captain W', [
        page(GATE_OPEN, 'trainer_WYRM_RIDER', 'right'),
        page(GATE_AFTER, 'trainer_WYRM_RIDER', 'down', cond=V(1)),
    ], TAG)
    SL.set_pages(FILES[460], 460, 'Sigrun on the Wall (Weighed & Hangout)', SIGRUN_WALL_PAGES, TAG)
    SL.set_pages(FILES[864], 864, 'Sigrun at Rift Overlook', RIFT_SIGRUN_PAGES, TAG)
    SL.set_pages(FILES[474], 474, 'Warden Sigrun Ashfall', SIGRUN_GYM_PAGES, TAG)
    SL.set_pages(FILES[929], 929, 'Dr. Quent', QUENT_PAGES, TAG)
    SL.set_pages(FILES[928], 928, 'Dominar Hrothgar', HROTHGAR_928_PAGES, TAG)

    # Patch multi-page V140-gated story events on 460, 930, 926, 892, 893
    SL.patch(FILES[460], 460, events_460(), None, TAG)
    SL.patch(FILES[930], 930, events_930(), None, TAG)
    SL.patch(FILES[926], 926, events_926(), None, TAG)
    SL.patch(FILES[892], 892, events_892(), None, TAG)
    SL.patch(FILES[893], 893, events_893(), None, TAG)

    print(f'[story_ch19] Rebuilt Ch19 V140 progression across 9 maps '
          f'(removed {r460 + r864 + r474 + r929} legacy clones)')


if __name__ == '__main__':
    apply()
