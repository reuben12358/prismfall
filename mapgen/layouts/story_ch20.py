#!/usr/bin/env python3
"""layouts/story_ch20.py — Chapter 20 'The Festival of Champions' (story/39_SCRIPT_CH20.md)

Replaces all 13 legacy conditionless placeholder NPCs with proper V141 (CH20_STEP 0 -> 16)
multi-page progression across Maps 482, 483, 485, 487, 489, 490, and 499:
  - Map 482 (Eighteen Gates): Day 0 Archseer Dask — Veil Gate Stays Shut (S155 OFF)
  - Map 483 (Basilica Close): Tamsin Banners & Rook-Tamsin Ribbon, Day 0 Draw (:ch20_colors, 0 -> 1),
                              Envoy Okoro (:ch20_envoy, 4 -> 5), Day 5 Night of Masques + Ilsa/Sigrun Truce
                              (S157, 7 -> 8), Calla Wren (:ch20_calla, 8 -> 9)
  - Map 485 (Basilica Crypts): PRESERVED Hidden Day-0 Basilica Crypts Kestrel Gauntlet at [18, 32] (S970/S971)
  - Map 499 (Festival Grounds): Day 1 Opening Ceremony & Vision (S156, 1 -> 2), Day 2 R16 Juno J4 (2 -> 3),
                                Day 3 Corvin & Wenlow's Empty Seat + Okoro (4 -> 5), Day 4 QF Kaito Ren (5 -> 6),
                                Day 5 'The Good Tea' & Corvin's Warning (6 -> 7),
                                Day 6 SF Kestrel K8 with Dynamic S971 Continuity & Morwen's Letter (12 -> 14)
  - Map 487 (Accord Palace): Sovereign Valen Private Audience (:ch20_audience + GO_EARLY_CROWN, S158, 9 -> 10),
                             Ilsa 'Little Owl' (:sq_little_owl) & Interlude V reflection (10 -> 12)
  - Map 489 (Memorial Garden): Day 2 Garden Court Gathering (3 -> 4),
                               Eve of Day 7 — 'The Last Ordinary Night' Companion Terrace (14 -> 15)
  - Map 490 (Hall of Eighteen Doors): Professor Larch dawn speech & Kaito Dawn Tunnel Send-Off (15 -> 16, V102 = 21)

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

TAG = 'ch20'
STEP = 'CH20_STEP'

FILES = {
    482: '482_crownhaven_eighteen_gates.yaml',
    483: '483_upper_crownhaven_basilica_close.yaml',
    485: '485_basilica_crypts.yaml',
    487: '487_accord_palace_throne_room.yaml',
    489: '489_glassfall_memorial_garden.yaml',
    490: '490_temple_arena_hall_of_eighteen_doors.yaml',
    499: '499_festival_grounds_court_of_eight_pavilions.yaml',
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
# MAP 482 — EIGHTEEN GATES: DAY 0 VEIL GATE STAYS SHUT (S155 OFF)
# =============================================================================================
def events_482():
    return [
        _at(ev('Ch20: Archseer Dask (Veil Gate Stays Shut)',
               page([], through=True),
               page([
                   S('pfm_face("Ch20: Archseer Dask (Veil Gate Stays Shut)", :player)'),
                   '\\pf[HOLLIS,neutral]Chancellor Hollis: Just one ceremonial night, Archseer! Open the Veil Gate for the Festival guests!',
                   '\\pf[DASK,angry,,Ch20: Archseer Dask (Veil Gate Stays Shut)]Dask: The Glass is leaking already. I won\'t open a door inside a cracking wall.',
                   '\\pf[DASK,neutral,,Ch20: Archseer Dask (Veil Gate Stays Shut)]Dask: Walk up to Basilica Close, traveler. Hierophant Ellery is waiting to enter your colors for the Festival draw.',
                   S('$game_switches[155] = false\n$game_variables[102] = 20 if $game_variables[102].to_i < 20'),
               ], 'DASK', 'down', cond={'var': ['STORY_CHAPTER', 20]}),
               page([], cond=V(2), through=True)), 32, 27),
    ]


# =============================================================================================
# MAP 483 — UPPER CROWNHAVEN BASILICA CLOSE
#   Tamsin (Banners + Ribbon), Hierophant Ellery (Day 0 Draw 0 -> 1), Envoy Okoro (4 -> 5),
#   Dorian (Day 5 Night of Masques + Ilsa/Sigrun Truce 7 -> 8, S157), Calla Wren (8 -> 9)
# =============================================================================================
TAMSIN_483_PAGES = [
    page([
        S('pfm_face("Tamsin", :player)'),
        '\\pf[TAMSIN,happy,,Tamsin]Tamsin: \\PN! You actually made it! Look up — quick, before the wind twists Dread!',
        N('Tamsin', "All eighteen! I finished hemming Nyx's banner at three in the morning — sorry, my hands are all pricked up, don't look at my thumbs!"),
        '\\pf[TAMSIN,neutral,,Tamsin]Tamsin: Listen, though — keep an eye on the trim tomorrow morning once the bells ring.',
        N('Tamsin', "Granny taught me an old Briarwick dye-trick. I wove plain truth-thread into every hem — white for every Warden ready to open their hand, grey for the ones still gripping tight."),
        '\\pf[TAMSIN,happy,,Tamsin]Tamsin: You\'ll see the whole continent\'s heart hanging right over our heads. Welcome to Crownhaven!',
    ], 'TAMSIN', 'down'),
    page([
        S('pfm_face("Tamsin", :player)'),
        '\\pf[TAMSIN,blush,,Tamsin]Tamsin: There. Zero sponsor logos, zero neon — just plain Briarwick silk. Sorry if it\'s crooked, my hands are still shaking from Hollis—',
        '\\pf[ROOK,happy]Rook: Hey — breathe, Tam. It\'s dead straight. Best merch I\'ve ever worn in my whole life.',
        '\\pf[ROOK,neutral]Rook: And look — Rotom\'s asleep in my pocket. Not filming it. Not posting it. Just keeping it.',
        '\\pf[TAMSIN,happy,,Tamsin]Tamsin: Come back alive after Day Seven, Rook Calder. We\'re opening a real studio — looms on the left, your sound-desk on the right.',
        '\\pf[ROOK,happy]Rook: Deal. First track\'s all yours.',
    ], 'TAMSIN', 'down', cond=V(8)),
    page([
        S('pfm_face("Tamsin", :player)'),
        '\\pf[TAMSIN,happy,,Tamsin]Tamsin: Eighteen white hems catching plain mountain wind, \\PN. Come visit our studio halfway between Briarwick and Lumen!',
    ], 'TAMSIN', 'down', cond={'switch': 160}),
]

ELLERY_DRAW_CMDS = [
    S('pfm_face("Hierophant Ellery", :player)'),
    N('Hierophant Ellery', 'Third from the crystal bowl: "The Unimprinted." Step forward and name the banner you will walk beneath on Opening Day.'),
    '\\pf[MAELIS,neutral]Maelis: Wear Elowen\'s green, child. The forest remembers who spoke for it when crowns forgot.',
    N('Zenith Councillor', "Zenith offers its crisp white coat — Meridian Concord always backs bright, forward-thinking talent."),
    '\\pf[NYX,smug]Nyx: Nadir\'s black, sweetheart. Independent as of Tuesday. Watch Chancellor Hollis turn purple if you put it on.',
    '\\pf[LARCH,neutral]Larch: Or none of them at all. Turn to page nine of the original Accord Charter, Chancellor — yes, the dusty page nobody reads.',
    N('Larch', '"The Unsworn." Nobody has walked onto Crownhaven\'s floor under plain cloth in sixty years. Still completely legal.'),
    CH([
        "Enter as \"The Unsworn.\" (Plain cloth)",
        "Wear Elowen's colors. (Silver & Dusk)",
        "Wear Zenith's colors. (White & Gold)",
        "Wear Nadir's colors. (Lantern-Amber & Black)",
    ], [
        [S('pf_choose(:ch20_colors, :unsworn)')],
        [S('pf_choose(:ch20_colors, :elowen)')],
        [S('pf_choose(:ch20_colors, :zenith)')],
        [S('pf_choose(:ch20_colors, :nadir)')],
    ], cancel=1),
    S('Prismfall::Festival.start if defined?(Prismfall::Festival) && !Prismfall::Festival.started?\n'
      'Prismfall::Festival.set_day(0) if defined?(Prismfall::Festival)\n'
      'Prismfall::Festival::Draw.resolve_delegations if defined?(Prismfall::Festival::Draw)\n'
      '$game_variables[141] = 1 if $game_variables[141].to_i < 1\n'
      '$game_variables[102] = 20 if $game_variables[102].to_i < 20\n'
      '$game_map.need_refresh = true'),
    N('Hierophant Ellery', "Your colors are entered on the Concordance roll. Report to the Festival Grounds tomorrow for Day One's Opening Ceremony."),
]

ELLERY_483_PAGES = [
    page(ELLERY_DRAW_CMDS, 'MAUD', 'down'),
    page([
        S('pfm_face("Hierophant Ellery", :player)'),
        N('Hierophant Ellery', "The draw is sealed. Take your place in the Festival Grounds for the Opening Ceremony and the rounds ahead."),
    ], 'MAUD', 'down', cond=V(1)),
]

DORIAN_MASQUES_CMDS = [
    S('pfm_face("Dorian", :player)'),
    '\\pf[DORIAN,panic,,Dorian]Dorian: Hold still, darling! Two hundred and forty-eight years banned and my leading princess is chewing the scenery literally!',
    '\\pf[JUNO,happy]Juno: Look, Understudy\'s totally ready! Wait — Dorian, is Chancellor Hollis actually marching Wardguard down the west arcade?!',
    '\\pf[DORIAN,smug,,Dorian]Dorian: Marvelous! Nothing boosts ticket buzz quite like an imminent arrest warrant!',
    '\\pf[ROOK,neutral]Rook: Ten thousand viewers would\'ve broken Lumen\'s servers for this clip, Tam — and honestly? Watching it with my actual eyes beats every lens I ever owned.',
    '\\pf[TAMSIN,happy]Tamsin: Shh — look! Dorian left his silver cane in the wings!',
    S('pbSEPlay("Crowd cheer", 75, 100) rescue nil'),
    '\\pf[DORIAN,neutral,,Dorian]Dorian: Ladies, gentlemen, assorted crowns, visiting delegates, and one visibly perspiring Chancellor in the third row.',
    '\\pf[DORIAN,happy,,Dorian]Dorian: For thirty years I staged the polite version of our history because polite lies pay the theatre rent. Tonight I drop the mask. Tonight we tell the truth!',
    S('pbSEPlay("Anim/HealBell", 70, 115) rescue nil'),
    {'wait': 20},
    '\\pf[CELESTINE,sad,,Celestine]Celestine: "I broke my father\'s chain and drowned my father\'s city."',
    N('Celestine', '"Both are true. I would break the chain again."'),
    '\\pf[HOLLIS,angry,,Chancellor Hollis]Chancellor Hollis: Warden Ren! Clear these steps — this play is sedition under the Concordance Articles!',
    '\\pf[KAITO,neutral,,Kaito]Kaito: It\'s a three-hundred-year-old play, Chancellor. Sit down on the bench. You might learn something you skipped in clerk-school.',
    S('pbSEPlay("Crowd cheer", 85, 105) rescue nil'),
    N('Gilded King (Actor)', '"If heaven will not kneel, then mortals will forge a chain!"'),
    {'wait': 18},
    '\\pf[VOSS,happy]Voss: Bravo, Master Pell! Truly moving — they finally cast the king correctly.',
    # Backstage Ilsa <-> Sigrun Truce (CB_ILSA_VALEN_OWL Part 1)
    {'wait': 18},
    '\\pf[SIGRUN,neutral,,Sigrun]Sigrun: You wrote me a two-line letter at Wyrmrest, Provost. Read like a harbor tariff notice.',
    '\\pf[ILSA,neutral]Ilsa: You flew straight into Hrothgar\'s war anyway. Didn\'t seem like poetry would have slowed you down.',
    '\\pf[SIGRUN,sad,,Sigrun]Sigrun: In Lucent you told me he taught me how to hold a Dragon and taught you how to shut a door.',
    N('Sigrun', "You didn't know the punchline yet: both our fathers loved crowns more than their daughters, didn't they?"),
    '\\pf[ILSA,sad]Ilsa: ...He\'s so quiet in there now, Sigrun. Not cold — just tired down to the marrow.',
    N('Ilsa', "Walk with me to the Sanctum tonight. Please. I don't want to knock on that door alone."),
    '\\pf[SIGRUN,neutral,,Sigrun]Sigrun: Try and stop me, little owl.',
    S('$game_switches[157] = true\n$game_variables[141] = 8 if $game_variables[141].to_i < 8\n$game_map.need_refresh = true'),
]

DORIAN_483_PAGES = [
    page([
        S('pfm_face("Dorian", :player)'),
        '\\pf[DORIAN,smug,,Dorian]Dorian: Two hundred and forty-eight years banned, darling! Come back to Basilica Square on Day Five after Corvin gives you his news — and bring tissues!',
    ], 'DORIAN', 'down'),
    page(DORIAN_MASQUES_CMDS, 'DORIAN', 'down', cond=V(7)),
    page([
        S('pfm_face("Dorian", :player)'),
        '\\pf[DORIAN,happy,,Dorian]Dorian: The boards are still warm from Ansel Crewe\'s third act, darling. Someone beside the fountain is waiting to speak with you before you climb to Valen\'s Sanctum.',
    ], 'DORIAN', 'down', cond=V(8)),
]

CALLA_483_SCRIPT = r'''
pfm_face("Calla Wren", :player) if defined?(pfm_face)
pbMessage(_INTL("\\pf[CALLA,sad,,Calla Wren]Calla: I scanned you on Ferrow's dock ten months ago, \\PN. Logged your NULL code and handed Aurelian Voss your footsteps for half a year."))
pbMessage(_INTL("Calla: I told myself I was just filing forms. Then Mirefen burned. Let me do one honest thing before Day Seven."))
pbMessage(_INTL("Calla: I pulled partial Arena Engine schematics for Professor Larch — and if I slip back into Spire's basement tonight, I can copy the full breaker grid too."))
ch = pbMessage(_INTL("What will you tell Calla Wren?"), [
  _INTL("Shelter her on Edda's boat."),
  _INTL("Send her back for full schematics."),
  _INTL("Turn her away.")
], 1)
if ch == 0
  pf_choose(:ch20_calla, :shelter) if defined?(pf_choose)
  pbMessage(_INTL("\\pf[CALLA,sad,,Calla Wren]Calla: ...You'd rather take half a map than watch me get caught? Thank you, \\PN. Tell Larch I'm sorry I took so long."))
elsif ch == 1
  pf_choose(:ch20_calla, :send_back) if defined?(pf_choose)
  pbMessage(_INTL("\\pf[CALLA,neutral,,Calla Wren]Calla: Understood. Give Larch the first half — I'll get the rest out by midnight."))
else
  pf_choose(:ch20_calla, :turn_away) if defined?(pf_choose)
  pbMessage(_INTL("\\pf[CALLA,sad,,Calla Wren]Calla: ...Fair enough. I earned that."))
end
$game_variables[141] = 9 if $game_variables[141].to_i < 9
$game_map.need_refresh = true
'''.strip()

CALLA_483_PAGES = [
    page([], through=True),
    page([S(CALLA_483_SCRIPT)], 'CALLA', 'left', cond={'switch': 157}),
    page([], cond=V(9), through=True),
]

OKORO_ENVOY_SCRIPT = r'''
pfm_face("Envoy Okoro", :player) if defined?(pfm_face)
pbMessage(_INTL("\\pf[OKORO,neutral,,Envoy Okoro]Okoro: Good afternoon, Champion-hopeful. The Concert sent me across Hallow Strait to decide permanent Severance — closing Velmora's sea-lanes for a century."))
pbMessage(_INTL("Okoro: Every topside report calls your Bleed an incurable contagion. Bring me hard proof otherwise before sunset, or I stamp the wax."))
proofs = 0
proofs += 1 if $game_switches[131]
proofs += 1 if $game_switches[144]
proofs += 1 if $game_switches[221] || $game_switches[222]
if proofs >= 2
  ch = pbMessage(_INTL("Answer Envoy Delphine Okoro:"), [_INTL("Present the evidence."), _INTL("Plead with her.")], 1)
else
  ch = 1
  pbMessage(_INTL("Answer Envoy Delphine Okoro:"), [_INTL("Plead with her.")], 1)
end
if ch == 0
  pf_choose(:ch20_envoy, :proof) if defined?(pf_choose)
  pbMessage(_INTL("\\pf[OKORO,neutral,dots,Envoy Okoro]Okoro: ...Induced. Mechanically accelerated. Not caught — caused. And therefore curable."))
  pbMessage(_INTL("\\pf[OKORO,happy,,Envoy Okoro]Okoro: I will file against Severance tonight. The Concert reads what is written on official letterhead — and I write very loudly."))
else
  pf_choose(:ch20_envoy, :plea) if defined?(pf_choose)
  pbMessage(_INTL("\\pf[OKORO,sad,,Envoy Okoro]Okoro: I believe every earnest word you just spoke, child. I still have to draft Severance on the data in front of me."))
end
$game_variables[141] = 5 if $game_variables[141].to_i < 5
$game_map.need_refresh = true
'''.strip()

OKORO_483_PAGES = [
    page([
        S('pfm_face("Envoy Okoro", :player)'),
        '\\pf[OKORO,neutral,,Envoy Okoro]Okoro: The Concert of Regions is observing your Festival closely, challenger. Speak with me on Day Three once the exhibitions open.',
    ], 'OKORO', 'down'),
    page([S(OKORO_ENVOY_SCRIPT)], 'OKORO', 'down', cond=V(4)),
    page([
        S('pfm_face("Envoy Okoro", :player)'),
        IF('(pf_choice(:ch20_envoy) == :proof)', [
            '\\pf[OKORO,happy,,Envoy Okoro]Okoro: My dispatch against Severance is already crossing Hallow Strait. Win your tournament — the world is watching.',
        ], [
            '\\pf[OKORO,sad,,Envoy Okoro]Okoro: I will watch the Finals myself before I seal the wax. Show me Velmora deserves an open sea.',
        ]),
    ], 'OKORO', 'down', cond=V(5)),
]


# =============================================================================================
# MAP 485 — BASILICA CRYPTS: PRESERVED HIDDEN DAY-0 KESTREL ALCOVE [18, 32] (DO NOT MOVE!)
# =============================================================================================
# Untouched — live-verified in mkxp-z (S970 / S156 / S971).


# =============================================================================================
# MAP 499 — FESTIVAL GROUNDS COURT OF EIGHT PAVILIONS:
#   Day 1 Ceremony (1 -> 2, S156), Day 2 R16 Juno J4 (2 -> 3), Day 3 Corvin & Wenlow Seat + Okoro (4 -> 5),
#   Day 4 QF Kaito Ren (5 -> 6), Day 5 'The Good Tea' & Corvin Warning (6 -> 7),
#   Day 6 SF Kestrel K8 with Dynamic S971 Continuity & Morwen's Letter (12 -> 14)
# =============================================================================================
DAY1_CEREMONY = [
    S('Prismfall::Festival.start if defined?(Prismfall::Festival) && !Prismfall::Festival.started?\nPrismfall::Festival.set_day(1) if defined?(Prismfall::Festival)'),
    N('Ceremony Herald', "Eighteen Wardens, eighteen Plates, and sixteen contenders under one sky! The Festival of Champions is open!"),
    S('pbSEPlay("Crowd cheer", 85, 100) rescue nil\npbSEPlay("PF_Badge_Chord_18", 80, 100) rescue nil'),
    {'wait': 24},
    S('if defined?(pfm_cutscene)\n  pfm_cutscene(:CH20_VISION)\nelse\n  $game_screen.start_flash(Color.new(255, 255, 255, 255), 36)\nend'),
    {'wait': 30},
    N('???', "...Little light."),
    N('???', "You have carried me far across the broken roads."),
    S('pfm_cutscene(:CH20_VISION_END) if defined?(pfm_cutscene)'),
    {'wait': 20},
    '\\pf[JUNO,panic]Juno: \\PN! Hey — hey, breathe! Look at me, you\'re okay, you\'re back in the stands!',
    IF('(pf_choice(:ch16_rook) == :hold)', [
        S('pbSEPlay("Glitch Tear Static", 75, 95) rescue nil\npfm_flash(210, 240, 255, 12, 160)'),
        '\\pf[ROOK,smug]Rook: Surprise, Crownhaven! Forty thousand pairs of eyes — roll the Spire vault tape!',
        '\\pf[VOSS,neutral]Voss: Rogue contractor. Internal inquiry ongoing. Carry on with the draw, Hierophant.',
    ]),
    S('$game_switches[156] = true\n$game_variables[141] = 2 if $game_variables[141].to_i < 2\n$game_map.need_refresh = true'),
]

JUNO_R16_CMDS = [
    S('pfm_face("Juno Pavilion", :player)'),
    S('Prismfall::Festival.set_day(2) if defined?(Prismfall::Festival)'),
    '\\pf[JUNO,happy,,Juno Pavilion]Juno: Okay — okay, don\'t laugh if my voice cracks, I practiced this speech in the mirror six times and forgot literally all of it the second I walked out the tunnel!',
    N('Juno', "Look at us, \\PN! Remember Ferrow's foggy dock?! Sweetpea was this tiny little Bounsweet hiding behind my satchel, and I spilled half my seed packets trying to challenge you to a one-on-one!"),
    '\\pf[JUNO,neutral,,Juno Pavilion]Juno: Eighteen roads later, I\'m standing here wearing Uncle Rowan\'s cloak — and I\'m not scared of what\'s in front of us anymore.',
    IF('$game_switches[223]', [
        S('Pokemon.play_cry(:OGERPON) rescue nil'),
        '\\pf[JUNO,happy,,Juno Pavilion]Juno: Look — even Ogerpon wanted a fair rematch with your partner!',
    ]),
    '\\pf[JUNO,happy,,Juno Pavilion]Juno: No holding back, best friend! Let\'s show Crownhaven what grew out of Hale\'s Bramble!',
    IF('(Prismfall.rival_battle(:RIVAL_JUNO, "Juno", 4, field: :PRISM_ARENA) ? true : false)', [
        '\\pf[JUNO,happy,,Juno Pavilion]Juno: Best fight of my whole life! Go win this whole ridiculous mountain, \\PN — I\'ll be yelling loudest from the rail!',
        N('Juno', "Catch your breath out in the Glassfall Memorial Garden — I'll meet you by the blossoms!"),
        S('$game_variables[141] = 3 if $game_variables[141].to_i < 3\n$game_map.need_refresh = true'),
    ]),
]

JUNO_499_PAGES = [
    page([
        S('pfm_face("Juno Pavilion", :player)'),
        '\\pf[JUNO,happy,,Juno Pavilion]Juno: Look at Elowen\'s pavilion — blossom lanterns all the way up the eaves! No matter what the bracket draws, we came a long way from Ferrow\'s dock.',
    ], 'JUNO', 'down'),
    page(JUNO_R16_CMDS, 'JUNO', 'down', cond=V(2)),
    page([
        S('pfm_face("Juno Pavilion", :player)'),
        '\\pf[JUNO,happy,,Juno Pavilion]Juno: Meet me over in the Glassfall Memorial Garden when you catch your breath!',
    ], 'JUNO', 'down', cond=V(3)),
    page([
        S('pfm_face("Juno Pavilion", :player)'),
        '\\pf[JUNO,happy,,Juno Pavilion]Juno: Go win the whole mountain, \\PN — Sweetpea and I are cheering from the front rail!',
    ], 'JUNO', 'down', cond=V(4)),
]

KAITO_QF_CMDS = [
    S('pfm_face("Warden Kaito (Festival Veteran)", :player)'),
    S('Prismfall::Festival.set_day(4) if defined?(Prismfall::Festival)'),
    '\\pf[KAITO,happy,,Warden Kaito (Festival Veteran)]Kaito: Zero seals to eighteen, kid. Look how far your boots carried you.',
    N('Kaito', "No rookies today. No holding the door half-shut."),
    S('Pokemon.play_cry(:LUCARIO) rescue nil'),
    '\\pf[KAITO,neutral,,Warden Kaito (Festival Veteran)]Kaito: After Marrowgate — after you stood beside me in Lucent instead of letting me hide behind my jaw-scar — you\'re the only trainer in Velmora I owe an honest fight.',
    '\\pf[KAITO,angry,,Warden Kaito (Festival Veteran)]Kaito: Everything I\'ve got! Stand up one more time, kid!',
    S('setBattleRule("field", :COLOSSEUM) if defined?(FieldEffects)'),
    # [Claude 2026-12-14] was v100: the Hard copy of his Lv 15-20 Ferrow's Landing rookies; v92 is his Festival team
    IF('(TrainerBattle.start(:LEADER_KAITO, "Kaito", 92) ? true : false)', [
        S('Pokemon.play_cry(:LUCARIO) rescue nil'),
        '\\pf[KAITO,happy,,Warden Kaito (Festival Veteran)]Kaito: Ha! Knocked my whole veteran line flat — and Sawk\'s still trying to figure out how you cracked his belt!',
        '\\pf[KAITO,neutral,,Warden Kaito (Festival Veteran)]Kaito: A fist is a promise, \\PN. And an open hand is the harder half. Go finish what we started on Elowen Coast.',
        S('pbReceiveItem(:FOCUSSASH)'),
        S('$game_variables[141] = 6 if $game_variables[141].to_i < 6\n$game_map.need_refresh = true'),
        {'selfswitch': ['A', True]},
    ]),
]

KAITO_499_PAGES = [
    page([
        S('pfm_face("Warden Kaito (Festival Veteran)", :player)'),
        '\\pf[KAITO,happy,,Warden Kaito (Festival Veteran)]Kaito: Good to see you on the grounds, kid. Wait till the Quarterfinal on Day Four — no rookie bench, no swaps, just an honest dojo fight.',
    ], 'KAITO', 'down'),
    page(KAITO_QF_CMDS, 'KAITO', 'down', cond=V(5)),
    page([
        S('pfm_face("Warden Kaito (Festival Veteran)", :player)'),
        '\\pf[KAITO,happy,,Warden Kaito (Festival Veteran)]Kaito: What a bout! Go catch your breath — Corvin\'s looking for you over by Nadir\'s pavilion before Day Five.',
    ], 'KAITO', 'down', cond=V(6)),
]

CORVIN_DAY3_SCRIPT = r'''
pfm_face("Ch20: Day 3 Envoy Okoro & Wenlows Empty Seat", :player) if defined?(pfm_face)
Prismfall::Festival.set_day(3) if defined?(Prismfall::Festival)
Pokemon.play_cry(:CHANSEY) rescue nil
if $game_switches[222]
  pbMessage(_INTL("\\pf[CORVIN,neutral,,Ch20: Day 3 Envoy Okoro & Wenlows Empty Seat]Corvin: Keep moving, \\PN — don't stand there leaking sympathy over my sterile gauze."))
  pbMessage(_INTL("\\pf[CORVIN,sad,,Ch20: Day 3 Envoy Okoro & Wenlows Empty Seat]Corvin: The boy never shut up about seeing Crownhaven's eighteen lanterns. Swore he'd climb the highest terrace and drink hot milk till his teeth ached."))
  pbMessage(_INTL("Corvin: So I reserved him the best seat on the terrace. Nobody has the poor taste to sit in it."))
  pbMessage(_INTL("\\pf[CORVIN,neutral,,Ch20: Day 3 Envoy Okoro & Wenlows Empty Seat]Corvin: Right. Enough sentiment — hand me that linen roll before this Hawlucha pecks my other elbow and I bill you ₽0."))
else
  pbMessage(_INTL("\\pf[CORVIN,sad,,Ch20: Day 3 Envoy Okoro & Wenlows Empty Seat]Corvin: Someone set Wenlow's dented bandage tin on an empty stool beside Nadir's banner with an untouched cup of warm milk. He'd have loved these pavilions."))
end
if !(Prismfall::Choices.made?(:ch20_envoy) rescue false)
  pbMessage(_INTL("\\pf[OKORO,neutral]Okoro: Good afternoon, Champion-hopeful. The Concert sent me across Hallow Strait to decide permanent Severance — closing Velmora's sea-lanes for a century."))
  pbMessage(_INTL("Okoro: Every topside report calls your Bleed an incurable contagion. Bring me hard proof otherwise before sunset, or I stamp the wax."))
  proofs = 0
  proofs += 1 if $game_switches[131]
  proofs += 1 if $game_switches[144]
  proofs += 1 if $game_switches[221] || $game_switches[222]
  ch = if proofs >= 2
         pbMessage(_INTL("Answer Envoy Delphine Okoro:"), [_INTL("Present the evidence."), _INTL("Plead with her.")], 1)
       else
         pbMessage(_INTL("Answer Envoy Delphine Okoro:"), [_INTL("Plead with her.")], 1)
         1
       end
  if ch == 0
    pf_choose(:ch20_envoy, :proof) if defined?(pf_choose)
    pbMessage(_INTL("\\pf[OKORO,neutral,dots]Okoro: ...Induced. Mechanically accelerated. Not caught — caused. And therefore curable."))
    pbMessage(_INTL("\\pf[OKORO,happy]Okoro: I will file against Severance tonight. The Concert reads what is written on official letterhead — and I write very loudly."))
  else
    pf_choose(:ch20_envoy, :plea) if defined?(pf_choose)
    pbMessage(_INTL("\\pf[OKORO,sad]Okoro: I believe every earnest word you just spoke, child. I still have to draft Severance on the data in front of me."))
  end
end
$game_variables[141] = 5 if $game_variables[141].to_i < 5
$game_map.need_refresh = true
'''.strip()

CORVIN_DAY5_CMDS = [
    S('pfm_face("Ch20: Day 3 Envoy Okoro & Wenlows Empty Seat", :player)'),
    S('Prismfall::Festival.set_day(5) if defined?(Prismfall::Festival)'),
    # Day 5 Morning Comedy: "The Good Tea" (Final laugh before climax!)
    '\\pf[LARCH,neutral]Larch: Sovereign. I brought — it\'s foolish — kelp tea.',
    '\\pf[BRANN,panic,sweat]Brann: Don\'t.',
    {'wait': 20},
    '\\pf[VALEN,happy]Valen: That\'s rather good.',
    '\\pf[LARCH,shocked,shock]Larch: ...THIRTY YEARS! THIRTY YEARS I\'VE MADE THAT TEA!',
    '\\pf[BRANN,crying]Brann: He\'s dying, Imelda, his taste buds turned to crystal—',
    '\\pf[VALEN,deadpan]Valen: My tongue is fine, Brann. Tastes like the sea I was born by.',
    '\\pf[LARCH,crying]Larch: I\'m not crying, it\'s the—',
    '\\pf[VALEN,happy]Valen: The tea. Yes. Very strong.',
    # Hard tonal shift — STRICT NO-JOKES ZONE begins!
    S('pfm_tone(-22, -20, -8, 40, 24)'),
    {'wait': 20},
    IF('$game_switches[222]', [
        '\\pf[CORVIN,neutral,,Ch20: Day 3 Envoy Okoro & Wenlows Empty Seat]Corvin: A word in the shade, \\PN. I\'ve been checking Valen\'s pulse privately for three days. Don\'t breathe a syllable to Hollis\'s clerks.',
        N('Corvin', "He has days left — perhaps not even a week. Every breath he takes is holding eighteen roaring Plates quiet with his own crystallizing bones."),
        '\\pf[CORVIN,sad,,Ch20: Day 3 Envoy Okoro & Wenlows Empty Seat]Corvin: And he\'s still going to step onto that Prism Arena floor on Day Seven and give you everything left in his lungs. Be gentle with what you say to him tonight.',
    ], [
        N('Sanctum Physician', "The Accord Council thinks His Grace is merely resting between rounds. He isn't."),
        N('Sanctum Physician', "He has days left — perhaps not even a week. Every breath he takes is holding eighteen roaring Plates quiet with his own crystallizing bones."),
        N('Sanctum Physician', "And he's still going to step onto that Prism Arena floor on Day Seven and give you everything left in his lungs. Be gentle with what you say to him tonight."),
    ]),
    S('pfm_tone(0, 0, 0, 0, 24)'),
    S('$game_variables[141] = 7 if $game_variables[141].to_i < 7\n$game_map.need_refresh = true'),
]

# DAY 6 SEMIFINAL KESTREL K8 — DYNAMIC S971 CONTINUITY (Day-0 Basilica Crypts Gauntlet!)
KESTREL_DAY6_SCRIPT = r'''
pfm_face("Ch20: Day 6 Semifinal (Kestrel K8)", :player) if defined?(pfm_face)
Prismfall::Festival.set_day(6) if defined?(Prismfall::Festival)
if $game_switches[971]
  # S971 ON: Day-0 Basilica Crypts already cleared — Kestrel fights bare-handed in TEAM COMPOST colors from Turn 1!
  pbSEPlay("Crowd cheer", 85, 105) rescue nil
  pbMessage(_INTL("\\pf[KESTREL,smug,,Ch20: Day 6 Semifinal (Kestrel K8)]Kestrel: Already left Aurelian Voss's fancy hardware smashed at the bottom of Princess Maren's Crypts before Day One, didn't I?"))
  pbMessage(_INTL("\\pf[KESTREL,neutral,,Ch20: Day 6 Semifinal (Kestrel K8)]Kestrel: Ten months ago on Ferrow's coast I told you I don't do fair fights. Turns out I lied — and you already beat the worst version of me down in the dark."))
  pbMessage(_INTL("\\pf[KESTREL,happy,,Ch20: Day 6 Semifinal (Kestrel K8)]Kestrel: No borrowed metal today, \\PN. Just equals! Just Morwen's blade, our teams, and the rematch we owe Tidewatch Station!"))
  Pokemon.play_cry(:AEGISLASH) rescue nil
  $game_screen.start_flash(Color.new(255, 240, 175, 130), 18) rescue nil
  if (pf_choice(:ch18_kestrel_ring) == :give_now rescue false)
    pbSEPlay("Anim/HealBell", 80, 120) rescue nil
    pbMessage(_INTL("\\pf[KESTREL,sad,,Ch20: Day 6 Semifinal (Kestrel K8)]Kestrel: Mum. You answered me down in the Crypts — answer me one more time up under the lights!"))
    pbMessage(_INTL("\\pf[KESTREL,happy,,Ch20: Day 6 Semifinal (Kestrel K8)]Kestrel: Look at that shine, \\PN — let's tear this stadium roof off!"))
  end
else
  # S971 OFF: Aegislash refuses the Meridian Gauntlet; Kestrel rips it off and hurls it into the moat!
  Pokemon.play_cry(:AEGISLASH) rescue nil
  pbSEPlay("Anim/metal", 85, 85) rescue nil
  $game_screen.start_shake(3, 14, 10) rescue nil
  pbWait(0.3)
  pbSEPlay("Anim/Water1", 85, 95) rescue nil
  pbSEPlay("Crowd gasp", 80, 100) rescue nil
  pbMessage(_INTL("\\pf[KESTREL,angry,,Ch20: Day 6 Semifinal (Kestrel K8)]Kestrel: Ten months ago I told you I don't do fair fights!"))
  pbMessage(_INTL("Kestrel: Turns out I lied! If I beat you, \\PN — I beat YOU!"))
  Pokemon.play_cry(:AEGISLASH) rescue nil
  $game_screen.start_flash(Color.new(255, 240, 175, 160), 20) rescue nil
  pbSEPlay("Crowd cheer", 90, 105) rescue nil
  if (pf_choice(:ch18_kestrel_ring) == :give_now rescue false)
    pbSEPlay("Anim/HealBell", 80, 120) rescue nil
    pbMessage(_INTL("\\pf[KESTREL,sad,,Ch20: Day 6 Semifinal (Kestrel K8)]Kestrel: Mum. Just this once. Answer me."))
    pbMessage(_INTL("\\pf[KESTREL,neutral,,Ch20: Day 6 Semifinal (Kestrel K8)]Kestrel: ...She'd have hated that Gauntlet. Come on, \\PN — show me everything!"))
  end
end
if Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 8, field: :PRISM_ARENA)
  pbSEPlay("GUI trainer card open", 70, 95) rescue nil
  pbMessage(_INTL("\\pf[YSOLDE,neutral]Ysolde: Ten years I kept her seal unbroken, Kestrel. You're ready to read it now."))
  pbMessage(_INTL("\\pf[KESTREL,sad,,Ch20: Day 6 Semifinal (Kestrel K8)]Kestrel: \"Kestrel. I didn't fail. I chose. There was a child in the light and I was nearest, and I'd have wanted someone to choose you.\""))
  pbMessage(_INTL("Kestrel: \"Be the kind of Vane that's nearest when it matters. I love you more than my seat, more than my name, more than my Plate. — Mum.\""))
  pbMessage(_INTL("\\pf[KESTREL,neutral,,Ch20: Day 6 Semifinal (Kestrel K8)]Kestrel: ...Then you take Valen tomorrow, \\PN. Take him for both of us."))
  pbMessage(_INTL("Kestrel: Juno's pulling everyone onto the Glassfall Memorial Garden terrace tonight for hot cider. Don't skip out on us before dawn."))
  pfm_item(:MORWENS_LETTER, 1, "Morwen's Letter") if defined?(pfm_item)
  $game_variables[114] = 5
  $game_variables[141] = 14 if $game_variables[141].to_i < 14
  $game_map.need_refresh = true
end
'''.strip()


def events_499():
    return [
        _at(ev('Ch20: Day 1 Opening Ceremony Herald',
               page([
                   N('Ceremony Herald', "Enter your colors with Hierophant Ellery up at Basilica Close first — then the Opening Ceremony begins!"),
               ], 'NPC 17', 'down'),
               page(DAY1_CEREMONY, 'NPC 17', 'down', cond=V(1)),
               page([
                   N('Ceremony Herald', "The Festival of Champions is underway! Report to your next opponent across the pavilions."),
               ], 'NPC 17', 'down', cond=V(2))), 31, 21),
        _at(ev('Ch20: Day 3 Envoy Okoro & Wenlows Empty Seat',
               page([], through=True),
               page([S(CORVIN_DAY3_SCRIPT)], 'CORVIN', 'down', cond=V(4)),
               page([
                   '\\pf[CORVIN,neutral,,Ch20: Day 3 Envoy Okoro & Wenlows Empty Seat]Corvin: Warden Kaito is stretching his knuckles by the south pavilion for Day Four. Don\'t keep your old teacher waiting.',
               ], 'CORVIN', 'down', cond=V(5)),
               page(CORVIN_DAY5_CMDS, 'CORVIN', 'down', cond=V(6)),
               page([
                   '\\pf[CORVIN,sad,,Ch20: Day 3 Envoy Okoro & Wenlows Empty Seat]Corvin: Go to Basilica Square for Dorian\'s play, then answer Valen\'s summons up in the Sanctum.',
               ], 'CORVIN', 'down', cond=V(7))), 30, 20),
        _at(ev('Ch20: Day 6 Semifinal (Kestrel K8)',
               page([], through=True),
               page([S(KESTREL_DAY6_SCRIPT)], 'KESTREL', 'down', cond=V(12)),
               page([], cond=V(14), through=True)), 28, 22),
    ]


# =============================================================================================
# MAP 487 — ACCORD PALACE SANCTUM: VALEN'S AUDIENCE (9 -> 10, S158) & ILSA "LITTLE OWL" (10 -> 12)
# =============================================================================================
VALEN_AUDIENCE_SCRIPT = r'''
pfm_face("Sovereign Valen", :player) if defined?(pfm_face)
if $game_switches[193] || (Prismfall.ruin_route? rescue false)
  pbMessage(_INTL("\\pf[VALEN,neutral,,Sovereign Valen]Valen: You carry twenty-three graves behind your shadow, and something older than the Accord is laughing behind your eyes."))
  pbMessage(_INTL("\\pf[AURELIUS,smug]Aurelius: Ten generations of clerks polishing the bars of their own cage, and calling the bruise duty."))
  pbMessage(_INTL("\\pf[VALEN,angry,,Sovereign Valen]Valen: Tomorrow on the Ring, we settle whether Velmora belongs to ghosts or the living. Bring everything you have."))
  $game_switches[158] = true
  $game_variables[141] = 10 if $game_variables[141].to_i < 10
  $game_map.need_refresh = true
else
  pf_story_cg("cg_ch20_valen_audience") if defined?(Prismfall::StoryCG)
  pbMessage(_INTL("\\pf[VALEN,happy,,Sovereign Valen]Valen: Come in, \\PN. Close the latch before Brann sneaks back in to check whether I've eaten my broth. He's been hovering like an overprotective Coalossal since Tuesday."))
  pbMessage(_INTL("\\pf[VALEN,neutral,,Sovereign Valen]Valen: Sit down. I won't give you a throne-room defense. You walked eighteen roads; you've earned an honest explanation from a tired old man."))
  pbMessage(_INTL("\\pf[VALEN,sad,,Sovereign Valen]Valen: Morwen Vane didn't crack the Crown in AF 290. Aurelian's buried coils did."))
  pbMessage(_INTL("Valen: And I let the Accord pin her name to the glass anyway — because if the seven kings heard the Crown itself was cracked, the war you just stopped on Ossaria's dunes would have started ten years early."))
  pbMessage(_INTL("Valen: I traded one brave woman's honor to buy a continent ten quiet winters. And the worst confession I owe you? I hate myself for it — and I'd still make the same ugly trade tomorrow."))
  pbMessage(_INTL("\\pf[VALEN,neutral,,Sovereign Valen]Valen: When you defeat me on Day Seven — and after watching you dismantle Kaito's full squad yesterday, I have zero illusions about my knees holding up — I mean to crown you Sovereign."))
  pbMessage(_INTL("Valen: Your Legend splinter will mend the fissure in the Crown and hush all eighteen Plates for another century."))
  pbMessage(_INTL("\\pf[VALEN,sad,dots,Sovereign Valen]Valen: You will be... impossibly lonely up here, child. Every friend you love will age while you sit still holding the sky. I am deeply sorry. I see no other door."))
  ch = pbMessage(_INTL("How do you answer Sovereign Valen?"), [
    _INTL("\"There's another door. The Hymn. We give them back.\""),
    _INTL("\"Then I'll wear it. Somebody has to.\""),
    _INTL("\"Nobody decides that for me.\"")
  ], 1)
  if ch == 0
    pf_choose(:ch20_audience, :return) if defined?(pf_choose)
    pbMessage(_INTL("\\pf[PLAYER,neutral]\\PN: There's another door, Valen. Celestine's Hymn. We don't lock the Plates down — we give them back."))
    pbMessage(_INTL("\\pf[VALEN,angry,,Sovereign Valen]Valen: Give them back?! Let eighteen cities go dark in one night?! Watch Lake Rime drown Anja's harbor and autumn kill Verdance's orchards?!"))
    if $game_switches[151]
      pbMessage(_INTL("\\pf[PLAYER,neutral]\\PN: \"Not chained, not broken, not bought, not crowned — given back, as a gift is found.\""))
      pbMessage(_INTL("\\pf[VALEN,shocked,,Sovereign Valen]Valen: ...Princess Maren wrote that verse. I read the half-chorus for thirty years and assumed the rest was only an old nursery rhyme."))
      pbMessage(_INTL("\\pf[VALEN,sad,,Sovereign Valen]Valen: ...Could eighteen frightened kingdoms really open their hands at once?"))
    end
  elsif ch == 1
    pf_choose(:ch20_audience, :keep) if defined?(pf_choose)
    pbMessage(_INTL("\\pf[PLAYER,neutral]\\PN: Then I'll wear the Crown. Somebody has to keep them breathing."))
    pbMessage(_INTL("\\pf[VALEN,sad,,Sovereign Valen]Valen: Fifteen years old, and already talking like a Sovereign. Forgive me, child."))
  else
    pf_choose(:ch20_audience, :refuse) if defined?(pf_choose)
    pbMessage(_INTL("\\pf[PLAYER,angry]\\PN: You don't get to hand me a prison sentence just because you're out of time. Nobody decides my life for me."))
    pbMessage(_INTL("\\pf[VALEN,happy,,Sovereign Valen]Valen: Good. Truly good. Walk onto that floor on Day Seven and force Velmora to hear your answer yourself."))
  end
  $game_switches[158] = true
  $game_variables[141] = 10 if $game_variables[141].to_i < 10
  pbMessage(_INTL("\\pf[VALEN,panic,,Sovereign Valen]Valen: Wait. Tonight. I could set the Crown on your brow tonight — skip the Final so I don't have to hurt your Pokémon first."))
  Prismfall.checkpoint(false) if defined?(Prismfall) && Prismfall.respond_to?(:checkpoint)
  early = pbMessage(_INTL("Sovereign Valen holds the trembling Crown out toward you."), [_INTL("Don't let him."), _INTL("Let him set the Crown on your brow tonight.")], 1)
  if early == 1
    pbMessage(_INTL("\\pf[ILSA,angry]Ilsa: Don't let him hand you anything tonight! He's not thinking — he's drowning!"))
    pf_warn("Ilsa warned you: nothing from his hands tonight. A Crown taken early can be taken again.") if defined?(pf_warn)
    if pbConfirmMessage(_INTL("Take the Crown tonight anyway?"))
      pbSEPlay("Mining ping", 90, 60) rescue nil
      pfm_flash(255, 240, 200, 10, 200) if defined?(pfm_flash)
      Prismfall.game_over(:GO_EARLY_CROWN)
    else
      pbMessage(_INTL("\\pf[VALEN,sad,,Sovereign Valen]Valen: ...No. You're right. Day Seven, then. Properly. Go and sleep."))
    end
  else
    pbMessage(_INTL("\\pf[VALEN,sad,,Sovereign Valen]Valen: ...No. You're right. Day Seven, then. Properly. One of us should get some rest."))
  end
  $game_map.need_refresh = true
end
'''.strip()

VALEN_487_PAGES = [
    page([
        S('pfm_face("Sovereign Valen", :player)'),
        '\\pf[VALEN,neutral,,Sovereign Valen]Valen: Enjoy the early rounds of the Festival, \\PN. Come up to my Sanctum after the Night of Masques — we have an honest conversation waiting.',
    ], 'VALEN', 'down'),
    page([S(VALEN_AUDIENCE_SCRIPT)], 'VALEN', 'down', cond=V(9)),
    page([
        S('pfm_face("Sovereign Valen", :player)'),
        '\\pf[VALEN,sad,,Sovereign Valen]Valen: Speak with Ilsa in the colonnade before you head back down, \\PN. Tomorrow is Kestrel\'s Semifinal — and Day Seven is ours.',
    ], 'VALEN', 'down', cond=V(10)),
    page([], cond={'switch': 159}, through=True),
]

ILSA_LITTLE_OWL_SCRIPT = r'''
pfm_face("Ch20: Ilsa (Little Owl)", :player) if defined?(pfm_face)
pf_story_cg("cg_ch20_little_owl_bedside") if defined?(Prismfall::StoryCG)
pbMessage(_INTL("\\pf[ILSA,neutral,,Ch20: Ilsa (Little Owl)]Ilsa: You chose a continent over a daughter for twenty years, Father. Fine. I heard why tonight — every word you never dared say aloud."))
pbMessage(_INTL("\\pf[ILSA,sad,,Ch20: Ilsa (Little Owl)]Ilsa: Then save your continent without making one more fifteen-year-old pay your invoice."))
pbMessage(_INTL("\\pf[VALEN,sad,dots]Valen: ...Little owl. You took them off."))
pbMessage(_INTL("\\pf[ILSA,sad,,Ch20: Ilsa (Little Owl)]Ilsa: It's quiet enough in here to listen now. Move over — your pillow's crooked."))
ch = pbMessage(_INTL("Ilsa glances back at you from the doorway."), [
  _INTL("Promise Ilsa you will fight to free both Arceus and Valen."),
  _INTL("Stay honest — you cannot promise what the Plates will do.")
], 1)
if ch == 0
  pf_choose(:sq_little_owl, :reconciled) if defined?(pf_choose)
  pbMessage(_INTL("\\pf[ILSA,happy,,Ch20: Ilsa (Little Owl)]Ilsa: Thank you. I'll hold my Mind Plate steady for you tomorrow — and Sigrun and I will sit with him tonight."))
else
  pf_choose(:sq_little_owl, :refused) if defined?(pf_choose)
  pbMessage(_INTL("\\pf[ILSA,neutral,,Ch20: Ilsa (Little Owl)]Ilsa: Honest to the last. That's why my father trusts you. Go rest before your Semifinal."))
end
pbWait(0.35)
pbSEPlay("Ring Glass Harmonic", 50, 95) rescue nil
pbMessage(_INTL("\\pf[VALEN,neutral]Valen: Order, not justice. Thirty years ago I chose order so people could wake up tomorrow. Was I wrong?"))
$game_variables[141] = 12 if $game_variables[141].to_i < 12
$game_map.need_refresh = true
'''.strip()


def events_487():
    return [
        _at(ev('Ch20: Ilsa (Little Owl)',
               page([], through=True),
               page([S(ILSA_LITTLE_OWL_SCRIPT)], 'ILSA', 'down', cond=V(10)),
               page([], cond=V(12), through=True)), 15, 16),
    ]


# =============================================================================================
# MAP 489 — GLASSFALL MEMORIAL GARDEN:
#   Day 2 Garden Court Gathering (3 -> 4) & Eve of Day 7 "The Last Ordinary Night" (14 -> 15)
# =============================================================================================
GARDEN_COURT_DAY2 = [
    S('pfm_face("Juno", :player)'),
    IF('($game_switches[229] || (pf_cond("flag(:ROWAN_ALIVE)") rescue false))', [
        IF('$game_switches[221]', [
            '\\pf[TEO,neutral]Teo: Hey, old man. Doctor Mott finally cleared me to walk the stairs.',
            N('Teo', "Thought somebody ought to tell you — I heard everything while I was Fixed."),
            N('Teo', "Every night you sat by my cot talking about Aunt Elin's plum trees? Heard every word. They aren't gone, Rowan. They're just waiting for the rain to stop."),
            '\\pf[JUNO,crying,,Juno]Juno: ...Uncle Rowan. Hold onto my hand. Don\'t let go.',
        ], [
            '\\pf[JUNO,sad,,Juno]Juno: Corvin says the Fixed are still dreaming behind the glass, Uncle Rowan.',
            N('Juno', "I can't un-do Ironreach. I can't un-burn Lumen. Still — I'm choosing to believe Aunt Elin hears us."),
        ]),
    ], [
        '\\pf[JUNO,sad,,Juno]Juno: I pressed one lily from Aunt Elin\'s Bride Tree before we climbed the mountain. Sit beside me a minute, \\PN.',
    ]),
    S('$game_variables[141] = 4 if $game_variables[141].to_i < 4\n$game_map.need_refresh = true'),
]

JUNO_EVE_DAY7 = [
    S('pfm_face("Juno", :player)'),
    '\\pf[JUNO,happy,,Juno]Juno: Hey! Grab a cup before Rook drinks the whole kettle — I saved you the big mug!',
    N('Juno', "You know what I keep thinking about tonight, \\PN? Not the Plates. Not Voss."),
    '\\pf[JUNO,neutral,,Juno]Juno: Apples. Ordinary autumn apple trees in Verdance.',
    N('Juno', "My whole life, the flowers in Aunt Elin's garden never dropped a single petal. Sounds pretty until you realize nothing ever gets to rest, either."),
    '\\pf[JUNO,happy,,Juno]Juno: Once we give the Plates back, I want to plant an orchard that turns orange in October, drops its leaves all over my shoes, and sleeps through winter like a normal tree!',
    IF('$game_switches[223]', [
        S('Pokemon.play_cry(:OGERPON) rescue nil'),
        '\\pf[JUNO,happy,,Juno]Juno: See? Even Ogerpon wants to jump in a leaf pile! Promise you\'ll come visit for the first cider press, okay?',
    ], [
        '\\pf[JUNO,happy,,Juno]Juno: Promise you\'ll come visit for the first cider press, okay?',
    ]),
]

JUNO_489_PAGES = [
    page([
        S('pfm_face("Juno", :player)'),
        '\\pf[JUNO,neutral,,Juno]Juno: Whenever the noise in the arena gets too loud, I come out here to the pool. The blossoms don\'t care who wins the Boon.',
    ], 'JUNO', 'down'),
    page(GARDEN_COURT_DAY2, 'JUNO', 'down', cond=V(3)),
    page([
        S('pfm_face("Juno", :player)'),
        '\\pf[JUNO,happy,,Juno]Juno: Everyone we helped across all seven kingdoms showed up for Day Three\'s exhibitions. Head over to Nadir\'s pavilion when you\'re ready!',
    ], 'JUNO', 'down', cond=V(4)),
    page(JUNO_EVE_DAY7, 'JUNO', 'down', cond=V(14)),
    page([
        S('pfm_face("Juno", :player)'),
        '\\pf[JUNO,happy,,Juno]Juno: Dawn\'s here, \\PN! Meet Larch and Kaito inside the Hall of Eighteen Doors — I\'ll be yelling loudest from the rail!',
    ], 'JUNO', 'down', cond=V(15)),
    page([
        S('pfm_face("Juno", :player)'),
        '\\pf[JUNO,happy,,Juno]Juno: Look at the blossoms, \\PN. No Bleed at the edges anymore — just plain spring wind.',
    ], 'JUNO', 'down', cond={'switch': 160}),
]

EVE_EDDA_SCRIPT = r'''
pfm_face("Ch20: Eve Terrace - Edda (Turn In for Dawn)", :player) if defined?(pfm_face)
pbMessage(_INTL("\\pf[EDDA,neutral,,Ch20: Eve Terrace - Edda (Turn In for Dawn)]Edda: Couldn't sleep either, eh, sprog? Here — chamomile, not Larch's kelp sludge."))
pbMessage(_INTL("\\pf[EDDA,happy,,Ch20: Eve Terrace - Edda (Turn In for Dawn)]Edda: Remember I told you I had a long-odds bet riding on Crownhaven? I didn't bet on you wearing the Sovereign's Crown."))
pbMessage(_INTL("Edda: I bet on you walking out of that eighteen-sided gold cage on your own two feet — with your mum's tuning-fork still whole in your pocket."))
pbMessage(_INTL("\\pf[EDDA,neutral,,Ch20: Eve Terrace - Edda (Turn In for Dawn)]Edda: Long odds are the only ones worth taking on this sea. Ready to catch three hours' sleep before Day Seven dawn?"))
if pbConfirmMessage(_INTL("Rest through the night and wake for Day 7 Dawn (The Grand Final)?"))
  pbFadeOutIn do
    $player.heal_party if $player
    $game_variables[141] = 15 if $game_variables[141].to_i < 15
    Prismfall::Festival.set_day(7) if defined?(Prismfall::Festival)
  end
  pbMessage(_INTL("\\pf[EDDA,happy]Edda: Dawn's breaking over the caldera, sprog. Head for the Hall of Eighteen Doors — Valen's waiting out on the Ring."))
  $game_map.need_refresh = true
else
  pbMessage(_INTL("\\pf[EDDA,neutral,,Ch20: Eve Terrace - Edda (Turn In for Dawn)]Edda: Take your time with the others round the kettle. I'll keep the chamomile warm."))
end
'''.strip()


def events_489():
    """Eve of Day 7 — 'The Last Ordinary Night' Companion Terrace Gathering (V141 == 14 -> 15)."""
    return [
        _at(ev('Ch20: Eve Terrace - Kestrel',
               page([], through=True),
               page([
                   S('pfm_face("Ch20: Eve Terrace - Kestrel", :player)'),
                   '\\pf[KESTREL,neutral,,Ch20: Eve Terrace - Kestrel]Kestrel: Don\'t stare, \\PN. Juno threatened to sic Tsareena on me if I skipped supper again.',
                   '\\pf[KESTREL,sad,,Ch20: Eve Terrace - Kestrel]Kestrel: ...Weird, isn\'t it? Half a year ago I couldn\'t imagine waking up without being furious at somebody.',
                   '\\pf[KESTREL,neutral,,Ch20: Eve Terrace - Kestrel]Kestrel: Ysolde mentioned Gravenmoor\'s Hospice roof leaks whenever it rains. And Hesper\'s lantern lens still needs polishing every Tuesday.',
                   '\\pf[KESTREL,smug,,Ch20: Eve Terrace - Kestrel]Kestrel: Figure once tomorrow\'s over, maybe I\'ll finally answer my grandmother\'s letters in complete sentences — and stop letting you beat me at everything without a rematch schedule.',
                   N('Kestrel', "Walk out of that arena tomorrow on your own two feet, \\PN. Deal?"),
               ], 'KESTREL', 'down', cond=V(14)),
               page([], cond=V(15), through=True)), 19, 22),

        _at(ev('Ch20: Eve Terrace - Rook',
               page([], through=True),
               page([
                   S('pfm_face("Ch20: Eve Terrace - Rook", :player)'),
                   '\\pf[ROOK,happy,,Ch20: Eve Terrace - Rook]Rook: Tell them, Tam! Tell the future Champion our grand post-Plate business plan!',
                   '\\pf[TAMSIN,happy,,Ch20: Eve Terrace - Tamsin]Tamsin: A plain stone shopfront halfway between Briarwick and Lumen — loom frames by the sunlit windows, Rook\'s acoustic board in the back, zero Meridian contracts anywhere near the door!',
                   '\\pf[ROOK,neutral,,Ch20: Eve Terrace - Rook]Rook: And zero livestream metrics! Just real musicians from Saltmere, Dex yelling Fizzbolt flavors out on the sidewalk once he wakes up — because he IS waking up tomorrow — and Rotom taking candid photos strictly when people ask.',
                   '\\pf[TAMSIN,blush,,Ch20: Eve Terrace - Tamsin]Tamsin: Oh, and we\'re weaving you a proper travel coat, \\PN. Plain wool. Zero kingdom colors.',
               ], 'ROOK', 'right', cond=V(14)),
               page([], cond=V(15), through=True)), 17, 19),

        _at(ev('Ch20: Eve Terrace - Tamsin',
               page([], through=True),
               page([
                   S('pfm_face("Ch20: Eve Terrace - Tamsin", :player)'),
                   '\\pf[TAMSIN,happy,,Ch20: Eve Terrace - Tamsin]Tamsin: Plain wool, double-stitched seams, and zero kingdom banners on the cuff — I already measured your shoulders by eye!',
               ], 'TAMSIN', 'down', cond=V(14)),
               page([], cond=V(15), through=True)), 18, 17),

        _at(ev('Ch20: Eve Terrace - Corvin',
               page([], through=True),
               page([
                   S('pfm_face("Ch20: Eve Terrace - Corvin", :player)'),
                   S('Pokemon.play_cry(:CHANSEY) rescue nil'),
                   '\\pf[CORVIN,neutral,,Ch20: Eve Terrace - Corvin]Corvin: Don\'t look so alarmed, \\PN — I am merely observing my colleagues consume sugar at midnight. Strictly clinical field work.',
                   '\\pf[CORVIN,sad,,Ch20: Eve Terrace - Corvin]Corvin: ...Wenlow used to pester me every single week in Mirefen to shut the Ward doors for twenty-four hours, ride down to Ebbmouth Beach, and sit on the sand doing absolutely nothing productive.',
                   N('Corvin', "Told me I'd probably try to bill the ocean for salt-water irritation."),
                   '\\pf[CORVIN,happy,,Ch20: Eve Terrace - Corvin]Corvin: If your plain sky comes back tomorrow... I think I\'ll finally take that Sunday off. Bring Chansey. Leave the mask in my coat.',
               ], 'CORVIN', 'up', cond=V(14, switch=222)),
               page([], cond=V(15), through=True)), 17, 23),

        _at(ev('Ch20: Eve Terrace - Sigrun',
               page([], through=True),
               page([
                   S('pfm_face("Ch20: Eve Terrace - Sigrun", :player)'),
                   '\\pf[SIGRUN,deadpan,,Ch20: Eve Terrace - Sigrun]Sigrun: If anyone tells Wyrmrest my Salamence is functioning as a glorified foot-warmer for an Antumbra scholar, I will feed them to Haxorus.',
                   '\\pf[ILSA,happy,,Ch20: Eve Terrace - Ilsa]Ilsa: He likes the quiet, Sigrun. And for the first time in fifteen years, so do I.',
                   '\\pf[ILSA,neutral,,Ch20: Eve Terrace - Ilsa]Ilsa: Whatever happens on the Ring tomorrow, \\PN — remember what you\'re looking at tonight. This is what Velmora looks like without a single Plate telling anyone what color to be.',
                   '\\pf[SIGRUN,neutral,,Ch20: Eve Terrace - Sigrun]Sigrun: And Kaito\'s over by the rail pretending he isn\'t tearing up like a proud dojo master. Go say goodnight — get some actual sleep before Valen throws his Zygarde at your head.',
               ], 'SIGRUN', 'up', cond=V(14)),
               page([], cond=V(15), through=True)), 19, 25),

        _at(ev('Ch20: Eve Terrace - Ilsa',
               page([], through=True),
               page([
                   S('pfm_face("Ch20: Eve Terrace - Ilsa", :player)'),
                   '\\pf[ILSA,happy,,Ch20: Eve Terrace - Ilsa]Ilsa: Look out over the clouds without earmuffs for once — quiet feels gentler than I remembered. Good luck at dawn, \\PN.',
               ], 'ILSA', 'right', cond=V(14)),
               page([], cond=V(15), through=True)), 16, 21),

        _at(ev('Ch20: Eve Terrace - Kaito',
               page([], through=True),
               page([
                   S('pfm_face("Ch20: Eve Terrace - Kaito", :player)'),
                   '\\pf[KAITO,happy,,Ch20: Eve Terrace - Kaito]Kaito: Look at that bunch, kid. Five kingdoms sitting round one kettle and nobody\'s reaching for a border map.',
                   '\\pf[KAITO,neutral,,Ch20: Eve Terrace - Kaito]Kaito: Whatever tomorrow throws at us, you already won the hard part. Rest your knees.',
               ], 'KAITO', 'right', cond=V(14)),
               page([], cond=V(15), through=True)), 15, 24),

        _at(ev('Ch20: Eve Terrace - Edda (Turn In for Dawn)',
               page([], through=True),
               page([S(EVE_EDDA_SCRIPT)], 'EDDA', 'up', cond=V(14)),
               page([], cond=V(15), through=True)), 18, 28),
    ]


# =============================================================================================
# MAP 490 — HALL OF EIGHTEEN DOORS: DAY 7 DAWN TUNNEL (15 -> 16, V102 = 21)
# =============================================================================================
LARCH_490_PAGES = [
    page([
        S('pfm_face("Professor Larch", :player)'),
        '\\pf[LARCH,neutral,,Professor Larch]Larch: Eighteen doors, eighteen Wardens — and every stone underneath this hall is humming like an over-wound dynamo. Rest at the healer\'s desk before every round.',
    ], 'LARCH', 'right'),
    page([
        S('pfm_face("Professor Larch", :player)'),
        '\\pf[LARCH,sad,,Professor Larch]Larch: Look at you. Fifteen years old, carrying a piece of heaven under your sternum, and you STILL forgot to button a warm coat against mountain wind.',
        '\\pf[LARCH,neutral,,Professor Larch]Larch: Listen to me closely, \\PN: Aurelian will make his move the moment the match ends. My lamp board is wired into Rook, Magnus, Nyx, and the whole ring — we\'ll crack his machine wide open from out here.',
        N('Larch', "Don't let Voss turn you into a part. He is devastatingly good at convincing people to become parts."),
        '\\pf[LARCH,happy,,Professor Larch]Larch: Now go out there and beat the Sovereign of Velmora. I\'ve lived fifty-six years and never once watched someone I love win anything. Show me how it looks.',
    ], 'LARCH', 'right', cond=V(15)),
    page([
        S('pfm_face("Professor Larch", :player)'),
        '\\pf[LARCH,happy,,Professor Larch]Larch: Eighteen empty doors and a plain blue sky above the dome. Come see my Registry board in the Concordance Spire lobby when you\'re ready.',
    ], 'LARCH', 'right', cond={'switch': 160}),
]


def events_490():
    return [
        _at(ev('Ch20: Day 7 Dawn Tunnel Herald',
               page([], through=True),
               page([
                   S('pfm_face("Ch20: Day 7 Dawn Tunnel Herald", :player)'),
                   '\\pf[KAITO,happy,,Ch20: Day 7 Dawn Tunnel Herald]Kaito: Look at you — from my little dojo in Ferrow\'s Landing all the way to the Dawn Tunnel.',
                   '\\pf[KAITO,neutral,,Ch20: Day 7 Dawn Tunnel Herald]Kaito: Every Warden in Velmora is watching from the gallery. Sovereign Valen\'s waiting out on the Ring — walk out there and finish it, kid!',
                   S('Prismfall::Festival.set_day(7) if defined?(Prismfall::Festival)\n'
                     '$game_variables[141] = 16\n'
                     '$game_variables[102] = 21 if $game_variables[102].to_i < 21\n'
                     'pf_chapter_card(21) if defined?(pf_chapter_card)\n'
                     '$game_map.need_refresh = true'),
               ], 'KAITO', 'down', cond=V(15)),
               page([
                   '\\pf[KAITO,happy,,Ch20: Day 7 Dawn Tunnel Herald]Kaito: The north doors open straight onto the Concordance Ring. Go show them what eighteen roads look like!',
               ], 'KAITO', 'down', cond=V(16)),
               page([], cond={'switch': 159}, through=True)), 12, 9),
    ]


def apply():
    # Remove legacy 1-page conditionless placeholder clones & stale Kestrel plaza event
    removed = 0
    removed += _remove_events(483, {
        'Ch20: Kestrel (Pre-Festival Secret Spar)',
        'Ch20: Festival Draw Steward (Day 0)',
        'Ch20: Dorian (Night of Masques - The Gilded King)',
        'Ch20: Calla Wren (Crowd Edge)',
    })
    removed += _remove_events(499, {
        'Ch20: Day 2 Round of 16 (Juno J4 / Dynamic Draw)',
        'Ch20: Day 5 Corvin Warning (The Good Tea)',
    })
    removed += _remove_events(489, {'Ch20: Garden Court Gathering'})
    removed += _remove_events(487, {'Ch20: Sovereign Valen Audience'})

    # Patch canon actors on 483, 499, 487, 489, 490
    SL.set_pages(FILES[483], 483, 'Tamsin', TAMSIN_483_PAGES, TAG)
    SL.set_pages(FILES[483], 483, 'Hierophant Ellery', ELLERY_483_PAGES, TAG)
    SL.set_pages(FILES[483], 483, 'Dorian', DORIAN_483_PAGES, TAG)
    SL.set_pages(FILES[483], 483, 'Calla Wren', CALLA_483_PAGES, TAG)
    SL.set_pages(FILES[483], 483, 'Envoy Okoro', OKORO_483_PAGES, TAG)

    SL.set_pages(FILES[499], 499, 'Juno Pavilion', JUNO_499_PAGES, TAG)
    SL.set_pages(FILES[499], 499, 'Warden Kaito (Festival Veteran)', KAITO_499_PAGES, TAG)

    SL.set_pages(FILES[487], 487, 'Sovereign Valen', VALEN_487_PAGES, TAG)
    SL.set_pages(FILES[489], 489, 'Juno', JUNO_489_PAGES, TAG)
    SL.set_pages(FILES[490], 490, 'Professor Larch', LARCH_490_PAGES, TAG)

    # Patch multi-page V141-gated events on 482, 499, 487, 489, 490
    # NOTE: Map 485 [18, 32] 'Ch20: Hidden Crypt Alcove (Kestrel)' is intentionally untouched (verified live in mkxp-z)!
    SL.patch(FILES[482], 482, events_482(), None, TAG)
    SL.patch(FILES[499], 499, events_499(), None, TAG)
    SL.patch(FILES[487], 487, events_487(), None, TAG)
    SL.patch(FILES[489], 489, events_489(), None, TAG)
    SL.patch(FILES[490], 490, events_490(), None, TAG)

    print(f'[story_ch20] Rebuilt Ch20 V141 progression across 482, 483, 487, 489, 490, 499 '
          f'(Map 485 Hidden Crypt Alcove preserved; removed {removed} legacy clones; added Eve of Day 7 Terrace & S971 K8 continuity)')


if __name__ == '__main__':
    apply()
