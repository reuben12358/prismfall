#!/usr/bin/env python3
"""layouts/story_ch18.py — Chapter 18 'The Hymn of Return' (story/37_SCRIPT_CH18.md)

Replaces all 7 legacy conditionless placeholder clones with proper V139 (CH18_STEP 0 -> 9)
multi-page progression stitched cleanly onto the canon actors on Maps 841, 440, 454, and 443:
  - Map 841 (Gloamwood Verge): Captain Rowe battle + Celestine intervention (S166, V139 2 -> 3)
  - Map 440 (Gloaming Duskwood): Bakery 'Phrasing' (3 -> 4), GO_FAIR_BARGAIN, War Envoys :war_legend (4 -> 5),
                                 and Celestine South Gate Chapter 18 Close (8 -> 9, V102 = 19)
  - Map 454 (Gym 17 Arena): Warden Celestine Aubade Oath-Wood Double (5 -> 6, Badge 17, TM21)
  - Map 443 (Great Tree Roots): Hymn of Return (6 -> 7, S151) & Kestrel K7 + Morwen's Ring + GO_STAY_OUT (7 -> 8, S152)

Zero duplicate cast sprites, zero printed (parenthesized narration) boxes, zero meta level-number dialogue.
"""
import glob
import os
import sys
import yaml

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import storylayer as SL
from story_early import P, N, S, IF, CH, MV, SW, page

TAG = 'ch18'
STEP = 'CH18_STEP'

FILES = {
    841: '841_the_gloamwood_verge.yaml',
    440: '440_gloaming.yaml',
    454: '454_gloaming_gym_arena.yaml',
    443: '443_great_tree_roots.yaml',
}


def V(n, **kw):
    return dict({'var': [STEP, n]}, **kw)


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
# MAP 841 — GLOAMWOOD VERGE: "BY ROYAL ORDER" (V139 2 -> 3, S166)
# =============================================================================================
ROWE_CHALLENGE = [
    S('pfm_face("Thornguard Captain Rowe (Ch18 Checkpoint)", :player)'),
    S('pfm_tone(-18, -16, 14, 14, 18)'),
    N('Thornguard Captain', "Halt right there! By Prince Caedmon's Forest Compact, Gloamwood is closed under Meridian charter!"),
    N('Thornguard Captain', "Sixteen seals or twenty — no Festival challengers pass this hedge! Turn back before my squad makes you!"),
    S('setBattleRule("field", :FAIRY_TALE) if defined?(FieldEffects)'),
    IF('(TrainerBattle.start(:THORNGUARD, "Captain Rowe") ? true : false)', [
        N('Thornguard Captain', "Stubborn kid! Fine — second squad, close the briars and hold the—"),
        S('pbSEPlay("Anim/HealBell", 80, 125) rescue nil\npfm_flash(215, 195, 255, 12, 120)'),
        {'wait': 24},
        '\\pf[CELESTINE,neutral,,Celestine at the Verge]Celestine: Captain Rowe.',
        N('Celestine', "Bar this child's step tonight, and the wood will mispronounce your name to your grandchildren."),
        S('pbSEPlay("GUI storage put down", 60, 80) rescue nil'),
        {'wait': 20},
        '\\pf[CELESTINE,happy,,Celestine at the Verge]Celestine: Ah — look who wandered back under my eaves. You were terribly rude about my turnip soup last winter, you know.',
        N('Celestine', "And entirely honest, which is why I liked you. It really was dreadful soup."),
        '\\pf[CELESTINE,neutral,,Celestine at the Verge]Celestine: Come along, little walker of the eighteen roads. Step light on the roots.',
        N('Celestine', "Remember Gloaming's single courtesy: always ask the price before your tongue says yes."),
        '\\pf[CELESTINE,smug,,Celestine at the Verge]Celestine: Always, darling. Even when the voice asking sounds as sweet as mine.',
        S('pfm_tone(0, 0, 0, 0, 20)'),
        S('$game_switches[166] = true\n$game_variables[139] = 3 if $game_variables[139].to_i < 3\n$game_variables[102] = 18 if $game_variables[102].to_i < 18\n$game_map.need_refresh = true'),
    ], [
        S('pfm_tone(0, 0, 0, 0, 20)'),
    ]),
]

ROWE_AFTER = [
    N('Thornguard Captain', "...Pass on to Gloaming, Festival walker. I have no desire for the trees to forget how to say my name."),
]

VERGE_CELESTINE_PAGES = [
    page([], through=True),
    page([
        '\\pf[CELESTINE,happy,,Celestine at the Verge]Celestine: Step up to Captain Rowe by the briar wall, little walker. Remember my single courtesy: always ask the price before your tongue says yes.',
    ], 'CELESTINE', 'up', cond=V(2)),
    page([], cond={'switch': 166}, through=True),
]


# =============================================================================================
# MAP 440 — GLOAMING DUSKWOOD: "PHRASING", GO_FAIR_BARGAIN, WAR ENVOYS, CHAPTER 18 CLOSE
# =============================================================================================
BAKERY_PHRASING = [
    S('pfm_face("Juno at Bakery Booth", :player)'),
    '\\pf[KESTREL,neutral,,Kestrel at Bakery Booth]Kestrel: Not in here, \\PN. Don\'t start. Meet me at the Great Tree roots after you finish Celestine\'s hall.',
    '\\pf[JUNO,happy,,Juno at Bakery Booth]Juno: Oh, ignore Mr. Thundercloud — I baked dusk-honey cakes to apologize for Caedmon being an absolute thorned turnip! Lady Celestine, please tell me you like them!',
    '\\pf[CELESTINE,neutral]Celestine: ...',
    '\\pf[CELESTINE,happy]Celestine: I have never tasted anything remotely like them.',
    N('Celestine', "I will remember them for the rest of my life."),
    '\\pf[KESTREL,deadpan,sweat,Kestrel at Bakery Booth]Kestrel: She can\'t lie.',
    '\\pf[CELESTINE,smug]Celestine: I cannot lie. I can, however, phrase.',
    '\\pf[JUNO,crying,,Juno at Bakery Booth]Juno: KESTREL, are they terrible?! Tell me the truth right now — I used twice the clover honey!',
    '\\pf[KESTREL,panic,,Kestrel at Bakery Booth]Kestrel: Why are you yelling at ME?! I ate FOUR!',
    '\\pf[JUNO,angry,,Juno at Bakery Booth]Juno: Wait — you ate four?! They WERE good! ...Wait, or are you just starving?!',
    '\\pf[KESTREL,deadpan,,Kestrel at Bakery Booth]Kestrel: Both can be true, Hale. Finish your gym, \\PN. At the roots.',
    S('pfm_set(:ch18_phrasing_seen) if defined?(pfm_set)\n$game_variables[139] = 4 if $game_variables[139].to_i < 4'),
    {'selfswitch': ['A', True]},
]

BAKERY_JUNO_AFTER = [
    S('pfm_face("Juno at Bakery Booth", :player)'),
    '\\pf[JUNO,happy,,Juno at Bakery Booth]Juno: Two envoys from Ashkaar and Isenmar are waiting up on the chapel steps. Take a warm cake for the walk — I swear I cut the honey in half on the second batch!',
]

FAIR_BARGAIN_CMDS = [
    S('pbSEPlay("Ring Glass Harmonic", 65, 130) rescue nil\npfm_flash(255, 220, 140, 12, 110)'),
    N('Moth Vendor', "Something rare for the colorless walker? Fresh from the twilight eaves."),
    N('Moth Vendor', "How about the true answer to your mother's final question?"),
    CH(['Buy it.', 'Ask what it costs.', 'Walk on.'], [
        [
            N('Moth Vendor', "Oh, lovely. No need to trouble yourself asking the price. You'll pay nicely either way."),
            S('Prismfall.checkpoint(false) if defined?(Prismfall) && Prismfall.respond_to?(:checkpoint)'),
            S('pf_warn("Remember Gloaming\'s single courtesy: always ask the price before your tongue says yes.") if defined?(pf_warn)'),
            CH(['Take the jar.', 'Ask the price first.'], [
                [
                    S('pbSEPlay("Ring Glass Harmonic", 85, 80) rescue nil\npfm_flash(255, 210, 130, 16, 180)'),
                    S('Prismfall.game_over(:GO_FAIR_BARGAIN)'),
                ],
                [
                    N('Moth Vendor', "Oh, dear — you've been taking tea with Celestine, haven't you?"),
                    N('Moth Vendor', "Your name, sweetheart. Just your name — easy to carry, lighter without it. ...No? Pity."),
                ],
            ], cancel=2),
        ],
        [
            N('Moth Vendor', "Your name, sweetheart. Just your name. ...No? Then walk on, clever thing."),
        ],
        [
            N('Moth Vendor', "Step light on the moss, clever thing."),
        ],
    ], cancel=3),
]

WAR_ENVOYS_DEBATE = [
    S('pfm_face("Envoy Hallgerd (Isenmar)", :player)\npfm_face("Envoy Tavi (Ashkaar)", :player)'),
    N('Hallgerd', "Unimprinted. Thane Eirik sends word — and because this cursed wood won't let me pretty it up, here it is plain:"),
    N('Hallgerd', "Isenmar is out of salt, out of coal, and out of winter. Kyogre sleeps restless in the Ice Vault beneath Lake Rime."),
    N('Hallgerd', "Calm the sea-titan to answer our horns east across Ossaria, and this war ends in one cold morning."),
    N('Tavi', "Dominar Hrothgar sends me for the mirror of that plea — and I can't dress it in poetry here either."),
    N('Tavi', "Our riders are bleeding out on wet sand. Reshiram waits inside Wyrmscar Rift."),
    N('Tavi', "Speak the oath early to wake its white fire, and boil the northern sea off our border before another squadron drowns."),
    N('Hallgerd', "You know the old coastal rhyme, Ashkaar. Wake one titan on the dunes, and its opposite answers from the horizon."),
    N('Tavi', "I know the rhyme by heart, skald. And my cousin died on the Rimed Sands Tuesday. I asked anyway."),
    CH(['Calm Kyogre for Isenmar.', 'Wake Reshiram for Ashkaar.', 'Neither.'], [
        [
            S('pf_choose(:war_legend, :calm_kyogre)'),
            N('Hallgerd', "...Then the sea rides east — as gently as an angry ocean can be steered."),
            N('Tavi', "And the white dragon will answer from the crags. Remember I told you without lying."),
        ],
        [
            S('pf_choose(:war_legend, :wake_reshiram)'),
            N('Tavi', "Then white fire flies west by dawn."),
            N('Hallgerd', "And the deep tide rises to meet it. You called both when you named one."),
        ],
        [
            S('pf_choose(:war_legend, :neither)'),
            '\\pf[PLAYER,neutral]\\PN: I\'m not turning two living legends loose on soldiers who just want to go home.',
            N('Hallgerd', "...Then we settle it on the sand with our own teams and our own blood."),
            N('Tavi', "Most honest thing anybody has said on these steps all week. Walk safe, kid."),
        ],
    ], cancel=3),
    S('$game_variables[139] = 5 if $game_variables[139].to_i < 5\n$game_map.need_refresh = true'),
]

ENVOY_PRE_HALLGERD = [
    N('Hallgerd', "I came south from Rimeholt under a truce-cloak. Speak with your friends at the bakery booth first, then hear us on the chapel steps."),
]
ENVOY_PRE_TAVI = [
    N('Tavi', "Ashkaar waits for honest ears. Catch your breath in town, then step up here when you're ready to hear both crowns."),
]
ENVOY_POST_HALLGERD = [
    N('Hallgerd', "Our words are spoken under Gloaming's canopy. Earn Celestine's Oath Seal — we ride back for Ossaria at dawn."),
]
ENVOY_POST_TAVI = [
    N('Tavi', "No more bargaining under twilight trees. Win your seventeenth seal; Wyrmrest waits south through the marches."),
]

CH18_CLOSE_CMDS = [
    S('pfm_face("Celestine at South Gate", :player)'),
    S('pbSEPlay("Anim/Wind1", 65, 95) rescue nil\npfm_flash(255, 232, 185, 14, 90)'),
    IF('$game_switches[223]', [
        S('Pokemon.play_cry(:OGERPON) rescue nil'),
        {'wait': 24},
    ]),
    '\\pf[CELESTINE,neutral,,Celestine at South Gate]Celestine: One seal left between you and the caldera, little walker. Sigrun Ashfall\'s.',
    '\\pf[CELESTINE,smug,,Celestine at South Gate]Celestine: The only Warden in Velmora harder to hold a polite conversation with than me — though she hits people with dragons instead of phrasing.',
    '\\pf[CELESTINE,sad,,Celestine at South Gate]Celestine: I cannot walk past these stones with you, darling.',
    N('Celestine', "Beneath the Pixie Plate's eaves, time sits gentle on my skin. Step one inch into ordinary sunlight, and I am sixty-one, stiff-kneed, and very, very tired."),
    '\\pf[CELESTINE,happy,,Celestine at South Gate]Celestine: Walk well across the sand, \\PN. Keep the song tucked warm in your pocket — and I\'ll meet you under Crownhaven\'s lamps to sing it loud enough for heaven to hear.',
    S('$game_variables[139] = 9\n$game_variables[102] = 19 if $game_variables[102].to_i < 19\npf_chapter_card(19) if defined?(pf_chapter_card)\n$game_map.need_refresh = true'),
]


# =============================================================================================
# MAP 454 — GYM 17 CELESTINE ARENA (V139 5 -> 6, BADGE 17, TM21)
# =============================================================================================
CELESTINE_GYM_FIGHT = [
    S('pfm_face("Warden Celestine Aubade", :player)'),
    '\\pf[CELESTINE,neutral,,Warden Celestine Aubade]Celestine: "Once upon a time" — that is the only hour Gloaming\'s clock has ever kept.',
    '\\pf[CELESTINE,happy,,Warden Celestine Aubade]Celestine: Listen closely, little walker. My chapel singers hummed over a shard of Glassfall for a whole turning of the moon — three hundred dusks without a single sunrise —',
    N('Celestine', "— until the stone learned my shy little ghost's heartbeat by name."),
    S('Pokemon.play_cry(:MIMIKYU) rescue nil'),
    {'wait': 16},
    '\\pf[CELESTINE,smug,,Warden Celestine Aubade]Celestine: Every good fairy tale holds one true creature hiding inside a borrowed rag so the world won\'t flinch when it looks closely.',
    '\\pf[CELESTINE,sad,,Warden Celestine Aubade]Celestine: Velmora wears eighteen divine Plates the exact same way, darling. My Mimikyu wears yellow cloth.',
    '\\pf[CELESTINE,happy,,Warden Celestine Aubade]Celestine: Come dance, then — let us see whether your heart keeps time when the music turns real!',
    IF('(Prismfall.gym_battle(17, double: true) ? true : false)', [
        S('Pokemon.play_cry(:SYLVEON) rescue nil'),
        {'wait': 16},
        '\\pf[CELESTINE,happy,,Warden Celestine Aubade]Celestine: "And they lived." Full stop. That is the whole sentence, darling.',
        N('Celestine', 'Not "happily," not "forever" — just lived. It\'s a kinder ending than most kings ever bother to write.'),
        '\\pf[CELESTINE,neutral,,Warden Celestine Aubade]Celestine: Take the Oath Seal. Seventeen down — one dragon gate left. Come down to the Great Tree\'s roots now; the singers have been waiting forty years to finish their song.',
        S('Prismfall.award_badge(17) if defined?(Prismfall) && Prismfall.respond_to?(:award_badge)'),
        S('pbReceiveItem(:TM21)'),
        S('$game_variables[139] = 6 if $game_variables[139].to_i < 6\n$game_map.need_refresh = true'),
        {'selfswitch': ['A', True]},
    ]),
]

CELESTINE_GYM_PAGES = [
    page(CELESTINE_GYM_FIGHT, 'CELESTINE', 'down'),
    page([
        S('pfm_face("Warden Celestine Aubade", :player)'),
        '\\pf[CELESTINE,happy,,Warden Celestine Aubade]Celestine: The choir is already gathering inside the Great Tree\'s roots, little walker. Meet me down at the Root Altar for the whole Hymn.',
    ], 'CELESTINE', 'down', cond={'self': 'A'}),
    page([
        S('pfm_face("Warden Celestine Aubade", :player)'),
        '\\pf[CELESTINE,happy,,Warden Celestine Aubade]Celestine: "And they lived." Carry the song south to Wyrmrest, darling.',
    ], 'CELESTINE', 'down', cond=V(7)),
]


# =============================================================================================
# MAP 443 — GREAT TREE ROOTS: HYMN OF RETURN (6 -> 7, S151) & KESTREL K7 (7 -> 8, S152)
# =============================================================================================
HYMN_SCENE = [
    S('pfm_face("Celestine at Root Altar", :player)'),
    S('pf_story_cg("cg_ch18_hymn_of_return") if defined?(Prismfall::StoryCG)'),
    '\\pf[CELESTINE,neutral,,Celestine at Root Altar]Celestine: Look at them, \\PN. Three generations learned these words in whispers so Crownhaven\'s Hierophants wouldn\'t snip them out of the prayer-books.',
    N('Celestine', "I have waited forty years — since the afternoon Princess Maren's last living chorister put my hand on this root — for someone colorless to walk under these eaves."),
    '\\pf[CELESTINE,happy,,Celestine at Root Altar]Celestine: Listen closely, little walker. They never sing the final verse for anyone else.',
    S('pbSEPlay("Anim/HealBell", 75, 110) rescue nil\npfm_flash(220, 210, 255, 18, 120)'),
    {'wait': 24},
    N('Gloaming Choir', "♪ Eighteen we borrowed, eighteen we keep / till the wounded land has learned to sleep; ♪"),
    N('Gloaming Choir', "♪ then one of no color, the eighteen roads walked, / shall carry them home, as the old ones talked — ♪"),
    N('Gloaming Choir', "♪ not chained, not broken, not bought, not crowned: / given back, as a gift is found. ♪"),
    S('pbSEPlay("Ring Glass Harmonic", 70, 125) rescue nil'),
    {'wait': 24},
    '\\pf[CELESTINE,neutral,,Celestine at Root Altar]Celestine: Hear the difference a single noun makes, darling?',
    N('Celestine', 'Sovereign Valen reads "one of no color" as vessel — a fresh jar to pour his dying pain into.'),
    N('Celestine', 'Aurelian Voss reads it as key — a brass tooth milled to finish his ancestor\'s engine.'),
    N('Celestine', 'The Hollow read it as hammer — an iron wedge to smash the sky open.'),
    '\\pf[CELESTINE,sad,,Celestine at Root Altar]Celestine: None of them stopped to read what Maren actually wrote. It says walker.',
    N('Celestine', "Someone who walked all eighteen roads, met the ordinary people living underneath every Plate, and still chose to open their hand."),
    '\\pf[CELESTINE,smug,,Celestine at Root Altar]Celestine: I cannot lie, \\PN. I can, however, sing.',
    '\\pf[CELESTINE,neutral,,Celestine at Root Altar]Celestine: Carry the Plates home, walker. And step gently on your way out — someone with eighteen seals in his coat is waiting deeper among the roots.',
    S('pfm_item(:HYMN_OF_RETURN, 1, "The Hymn of Return") if defined?(pfm_item)\n$game_switches[151] = true\n$game_variables[139] = 7 if $game_variables[139].to_i < 7\n$game_map.need_refresh = true'),
]

CELESTINE_ROOT_PAGES = [
    page([
        S('pfm_face("Celestine at Root Altar", :player)'),
        '\\pf[CELESTINE,neutral,,Celestine at Root Altar]Celestine: Earn the Oath Seal in my clearing above, little walker, and thirty voices will sing the final verse Crownhaven cut from the prayer-books.',
    ], 'CELESTINE', 'down'),
    page(HYMN_SCENE, 'CELESTINE', 'down', cond=V(6)),
    page([
        S('pfm_face("Celestine at Root Altar", :player)'),
        '\\pf[CELESTINE,neutral,,Celestine at Root Altar]Celestine: Someone with eighteen seals in his coat is waiting down by the root archway. Hear him out, little walker — he is more frightened than angry.',
    ], 'CELESTINE', 'down', cond=V(7)),
    page([
        S('pfm_face("Celestine at Root Altar", :player)'),
        '\\pf[CELESTINE,happy,,Celestine at Root Altar]Celestine: Meet me by Gloaming\'s south arch when you\'re ready for the Truce Road, walker.',
    ], 'CELESTINE', 'down', cond=V(8)),
    # Hide normal Celestine when Act V Ruin Gauntlet 4 takes over Map 443
    page([], cond={'switch': 'RUIN_ROUTE_ACTIVE'}, through=True),
]

K7_RING_GIVE = [
    S('pf_choose(:ch18_kestrel_ring, :give_now)'),
    S('pfm_take(:MORWENS_RING) if defined?(pfm_take) && pfm_has?(:MORWENS_RING)\npfm_take(:MORWENSRING) if defined?(pfm_take) && pfm_has?(:MORWENSRING)'),
    S('pbSEPlay("Anim/HealBell", 65, 128) rescue nil\npfm_flash(235, 240, 255, 14, 110)'),
    '\\pf[PLAYER,neutral]\\PN: Edda kept it ten years on the Dovetail. Said to give it back the day you wouldn\'t throw it away.',
    '\\pf[KESTREL,shocked,,Kestrel under the Roots (K7)]Kestrel: ...That\'s hers. The bevel on the silver — I used to twist it on her finger when I couldn\'t sleep.',
    '\\pf[KESTREL,sad,,Kestrel under the Roots (K7)]Kestrel: Why would you hand this to me right after I tried to knock you out of the Festival?',
    '\\pf[PLAYER,neutral]\\PN: Because I don\'t want a knight fighting for me, Kestrel. I want my friend walking in beside me.',
    {'wait': 24},
    '\\pf[KESTREL,neutral,,Kestrel under the Roots (K7)]Kestrel: ...It didn\'t light up. Course not. Not while I\'m still wearing Voss\'s collar on my other wrist.',
]

K7_RING_KEEP = [
    S('pf_choose(:ch18_kestrel_ring, :keep)'),
    {'wait': 16},
]

K7_SCENE = [
    S('pfm_face("Kestrel under the Roots (K7)", :player)'),
    '\\pf[KESTREL,angry,,Kestrel under the Roots (K7)]Kestrel: Stop walking! Don\'t take one more step down that trail!',
    N('Kestrel', "I put it all together, \\PN! Every rotten memo Voss left unlocked on his desk, every lie Valen stamped confidential in AF 290!"),
    '\\pf[KESTREL,panic,,Kestrel under the Roots (K7)]Kestrel: Voss wants a living battery to wire into his golden machine! Valen wants a fresh prison guard to turn into crystal piece by piece!',
    N('Kestrel', "Even the Hollow just want to swing you like a crowbar at the sky and pray you don't shatter first!"),
    '\\pf[KESTREL,crying,,Kestrel under the Roots (K7)]Kestrel: Don\'t you get it?! Not ONE of them cares whether you walk out of Crownhaven breathing!',
    N('Kestrel', "Everyone who loved you died keeping you safe — Morwen threw her name and her life on that floor for you, Ines wilted across the sea for you, even Corvin's loud little clinic kid stepped in front of a beam for you —"),
    '\\pf[KESTREL,angry,,Kestrel under the Roots (K7)]Kestrel: — NOT YOU TOO!',
    {'wait': 20},
    '\\pf[KESTREL,sad,,Kestrel under the Roots (K7)]Kestrel: Stay out of Crownhaven. Just this once, let ME be the reckless idiot!',
    N('Kestrel', "I have all eighteen badges too! Let me walk onto that Festival floor, beat Valen in front of forty thousand people, and force him to speak my mother's name while you're safe on Edda's ferry!"),
    '\\pf[KESTREL,neutral,,Kestrel under the Roots (K7)]Kestrel: Every fairy tale in this stupid forest has a knight and a dragon. I spent ten months sharpening myself into the knight.',
    S('pbSEPlay("Battle throw", 80, 100) rescue nil\nPokemon.play_cry(:AEGISLASH) rescue nil\npfm_shake(2, 12, 8)'),
    {'wait': 18},
    '\\pf[KESTREL,angry,,Kestrel under the Roots (K7)]Kestrel: ...Don\'t start with me right now, Morwen! I\'m trying to keep them ALIVE!',
    N('Kestrel', "If I have to break your team right here in the moss so you miss the Crownhaven draw — then fine! Hate me forever! At least you'll be alive to hate me!"),
    IF('(Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 7, field: :FAIRY_TALE, can_lose: true) ? true : false)', [
        S('pbSEPlay("Battle recall", 70, 100) rescue nil'),
        {'wait': 20},
        '\\pf[KESTREL,sad,,Kestrel under the Roots (K7)]Kestrel: ...Couldn\'t even stop you here. What kind of knight can\'t even win when it actually matters?',
    ], [
        S('Pokemon.play_cry(:AEGISLASH) rescue nil'),
        {'wait': 18},
        '\\pf[KESTREL,sad,,Kestrel under the Roots (K7)]Kestrel: Please. Just once, stay down.',
    ]),
    IF('(defined?(pfm_has?) && (pfm_has?(:MORWENS_RING) || pfm_has?(:MORWENSRING)))', [
        CH(["Press Morwen's Keystone Ring into his hand now.", 'Keep it until Crownhaven.'], [
            K7_RING_GIVE,
            K7_RING_KEEP,
        ], cancel=2),
    ]),
    '\\pf[KESTREL,neutral,,Kestrel under the Roots (K7)]Kestrel: Last time I\'ll ask like a decent human being, \\PN.',
    N('Kestrel', "Go back to Ferrow's Landing. Let me go to Crownhaven alone. Stay out of it?"),
    S('Prismfall.checkpoint(false) if defined?(Prismfall) && Prismfall.respond_to?(:checkpoint)'),
    S('pf_warn("Kestrel is not asking for himself. Whoever stays out, the Engine still needs someone.") if defined?(pf_warn)'),
    CH(["Yes. I'll stay out.", "No. I'm coming."], [
        [
            '\\pf[KESTREL,sad,,Kestrel under the Roots (K7)]Kestrel: ...Okay. Thank you.',
            N('Kestrel', "First time since Tidewatch you ever actually listened to me. Don't look back."),
            MV('Kestrel under the Roots (K7)', ['through_on', 'down', 'down', 'down', {'opacity': 0}]),
            S('Prismfall.game_over(:GO_STAY_OUT)'),
        ],
        [
            '\\pf[PLAYER,neutral]\\PN: No. I\'m coming to Crownhaven, Kestrel. And nobody else is dying in my place.',
            '\\pf[KESTREL,angry,,Kestrel under the Roots (K7)]Kestrel: Don\'t come! I mean it — you stubborn, impossible—',
            {'wait': 20},
            '\\pf[KESTREL,neutral,,Kestrel under the Roots (K7)]Kestrel: ...Fine. You never listen. Never did when we were five, either.',
            '\\pf[KESTREL,smug,,Kestrel under the Roots (K7)]Kestrel: Then hear me, \\PN: beat Sigrun, keep your neck intact on those dunes, and don\'t you dare lose before you reach my half of the bracket!',
            N('Kestrel', "See you under the lights."),
            S('$game_switches[152] = true\n$game_variables[114] = 4\n$game_variables[139] = 8 if $game_variables[139].to_i < 8\n$game_map.need_refresh = true'),
        ],
    ], cancel=2),
]

K7_PAGES = [
    page([], through=True),
    page(K7_SCENE, 'KESTREL', 'up', cond=V(7)),
    page([], cond=V(8), through=True),
]


def apply():
    # Remove all 7 legacy 1-page conditionless placeholder clones
    r841 = _remove_events(841, {'Ch18: Thornguard Captain (By Royal Order)'})
    r440 = _remove_events(440, {
        'Ch18: Bakery Booth (Phrasing)',
        'Ch18: Lantern-Moth Peddler (Fair Bargain)',
        'Ch18: War Envoys (Chapel Steps)',
    })
    r454 = _remove_events(454, {'Ch18: Celestine Story Checkpoint'})
    r443 = _remove_events(443, {
        'Ch18: Celestine (Hymn of Return)',
        'Ch18: Kestrel K7 & Morwens Ring',
    })

    # Patch canon actors with V139-gated multi-page progression
    SL.set_pages(FILES[841], 841, 'Thornguard Captain Rowe (Ch18 Checkpoint)', [
        page(ROWE_CHALLENGE, 'trainer_THORNGUARD', 'up'),
        page(ROWE_AFTER, 'trainer_THORNGUARD', 'right', cond={'switch': 166}),
    ], TAG)
    SL.set_pages(FILES[841], 841, 'Celestine at the Verge', VERGE_CELESTINE_PAGES, TAG)

    SL.set_pages(FILES[440], 440, 'Juno at Bakery Booth', [
        page([], through=True),
        page(BAKERY_PHRASING, 'JUNO', 'right', cond=V(3)),
        page(BAKERY_JUNO_AFTER, 'JUNO', 'right', cond=V(4, self='A')),
        page([], cond=V(9), through=True),
    ], TAG)
    SL.set_pages(FILES[440], 440, 'Lantern-Moth Vendor (GO_FAIR_BARGAIN)', [
        page(FAIR_BARGAIN_CMDS, 'trainer_BEAUTY', 'down'),
    ], TAG)
    SL.set_pages(FILES[440], 440, 'Envoy Hallgerd (Isenmar)', [
        page(ENVOY_PRE_HALLGERD, 'trainer_ISENMAR_SOLDIER_F', 'down'),
        page(WAR_ENVOYS_DEBATE, 'trainer_ISENMAR_SOLDIER_F', 'down', cond=V(4)),
        page(ENVOY_POST_HALLGERD, 'trainer_ISENMAR_SOLDIER_F', 'down', cond=V(5)),
        page([], cond=V(6), through=True),
    ], TAG)
    SL.set_pages(FILES[440], 440, 'Envoy Tavi (Ashkaar)', [
        page(ENVOY_PRE_TAVI, 'trainer_ASHKAAR_SOLDIER_F', 'down'),
        page(WAR_ENVOYS_DEBATE, 'trainer_ASHKAAR_SOLDIER_F', 'down', cond=V(4)),
        page(ENVOY_POST_TAVI, 'trainer_ASHKAAR_SOLDIER_F', 'down', cond=V(5)),
        page([], cond=V(6), through=True),
    ], TAG)
    SL.set_pages(FILES[440], 440, 'Celestine at South Gate', [
        page([], through=True),
        page(CH18_CLOSE_CMDS, 'CELESTINE', 'left', cond=V(8)),
        page([], cond=V(9), through=True),
    ], TAG)

    SL.set_pages(FILES[454], 454, 'Warden Celestine Aubade', CELESTINE_GYM_PAGES, TAG)
    SL.set_pages(FILES[443], 443, 'Celestine at Root Altar', CELESTINE_ROOT_PAGES, TAG)
    SL.set_pages(FILES[443], 443, 'Kestrel under the Roots (K7)', K7_PAGES, TAG)

    print(f'[story_ch18] Rebuilt Ch18 V139 progression across maps 841, 440, 454, 443 '
          f'(removed {r841 + r440 + r454 + r443} legacy clones)')


if __name__ == '__main__':
    apply()
