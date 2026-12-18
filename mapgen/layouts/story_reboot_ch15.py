"""Story reboot, Chapter 15 "The Iron Crucible": story/64_REBOOT_SCRIPT_CH15.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V164 RB_CH15_STEP, Cap 82, Magnus Gym 15):
  0 Cogsworth (400), outside Strade Works: Canon: RIVAL_ROMAN 3 (canLose) -> :ch15_roman_deal computed
    (:clean iff Prismfall::Tallies.roman_clean? AND you beat Roman) -> Roman card -> Interlude 9 (Roman,
    Loadout 9) -> Drafting Vault (405)                                                                -> 1
    Ruin: tag COMMANDER_HOLLIS 2 + RIVAL_ROMAN 4 -> straight to the Foundry Floor (403)               -> 2
  1 Drafting Vault (405, Roman POV): Solis's overdrive blueprint, Orin's offer (:clean -> "Pass." +
    Magnus's sabotage promise / :backs_orin -> Roman takes the seat) -> interlude ends -> 403         -> 2
  2 Foundry Floor (403): :backs_orin -> tag COMMANDER_HOLLIS 2 + LEADER_MAGNUS 50 first; Ruin -> Roman's
    catwalk line; then StageTableau "pf_stage_ch15_zekrom" -> Zekrom boss (:ZEKROM_ENGINE)             -> 3
  3 Cogsworth Gym 15 (413, Magnus): badge hook in 053_StoryReboot.rb                                  -> 4 (V102 = 16)

    python3 -I layouts/story_reboot_ch15.py && python3 -I build.py 400 403 405 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch15'
STEP = 'RB_CH15_STEP'
NAMES.update({'ROMAN': 'Roman', 'HOLLIS': 'Commander Hollis', 'ORIN': 'Director Orin', 'MAGNUS': 'Magnus',
              'SOLIS': 'Dr. Solis'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH15_STEP >= n
CH15 = {'var': ['STORY_CHAPTER', 15]}
INTER9 = {'var': ['INTERLUDE_ACTIVE', 9]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]


# ---- 400: Cogsworth — Roman's Crucible Clash (Scene 15.1) -----------------------------------------------------------
def cogsworth():
    canon = [
        N('Narration', "Commander Hollis's iron barricades ring Strade Works while Roman steps out from the gantry, arms crossed."),
        P('ROMAN', 'serious', "Look who crawled out of Antumbra. Magnus let Dr. Solis anchor Orin's Crucible core to Cogsworth's Iron Plate inside."),
        P('ROMAN', 'smug', "Magnus figures a working Crucible keeps his foundries running for a century. And Orin just made me an offer I'm weighing."),
        P('ROMAN', 'serious', "Show me what you're actually fighting for, \\PN. No speeches. Full six-on-six right here!"),
        IF('setBattleRule("field", :FACTORY); setBattleRule("canLose"); TrainerBattle.start(:RIVAL_ROMAN, "Roman", 3)',
           [S('pfm_set(:rb_ch15_beat_roman)'),
            P('ROMAN', 'deadpan', "...Huh. Fine. You actually mean it.")],
           [P('ROMAN', 'smug', "That's what I thought. Don't follow me in.")]),
        S('pf_choose(:ch15_roman_deal, (Prismfall::Tallies.roman_clean? && pfm?(:rb_ch15_beat_roman)) ? :clean : :backs_orin)'),
        S('$player.heal_party'),
    ] + BLACK + [
        S('pfm_card(:PF_RB_ROMAN_CARD, "SIDE STORY — STRADE WORKS FOUNDRY", "ROMAN")'),
        S('pf_interlude_start(9)'),
        SETV(1),
        {'transfer': {'map': 405, 'x': 12, 'y': 16, 'dir': 'up'}},
    ] + FADEIN
    ruin = [
        N('Narration', "Commander Hollis AND Roman block Strade Works together—side by side against you!"),
        P('HOLLIS', 'angry', "Cogsworth is sealed against you, \\PN. You aren't tearing another Plate out of Velmora!"),
        P('ROMAN', 'angry', "Never thought I'd stand next to a Mandate officer... but you left me no choice!"),
        IF('setBattleRule("field", :FACTORY); TrainerBattle.start(:COMMANDER_HOLLIS, "Hollis", 2, :RIVAL_ROMAN, "Roman", 4)', [
            N('Narration', "You force your way past the barricades into Strade Works."),
            SETV(2),
        ] + BLACK + [{'transfer': {'map': 403, 'x': 22, 'y': 31, 'dir': 'up'}}] + FADEIN),
    ]
    scene = [IF('$game_variables[164] == 0', [IF(RUIN, ruin, canon)])]
    t = strips('RB Strade Works gate', [(x, 36) for x in (64, 65, 66, 67)], CH15, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev('RB Roman (Strade gate)', (66, 35), page([]), page(scene, 'ROMAN', 'down', cond=CH15), page(HIDE, cond=AT(1))),
    ] + t


# ---- 405: Strade Works - Drafting Vault — Roman POV (Scene 15.2) ----------------------------------------------------
def drafting_vault():
    clean = [
        P('ROMAN', 'deadpan', "...Pass."),
        P('ORIN', 'shocked', "Excuse me?"),
        P('ROMAN', 'smug', "You heard me. I don't want a throne handed over on rigged blueprints—and I don't need you clearing \\PN out of my bracket."),
        P('ROMAN', 'serious', "Look at page four, Magnus. Your \"partner\" wired your own city to fry."),
        P('MAGNUS', 'angry', "...So she did. Thank you, boy. I'll handle the secondary relays myself when the time comes."),
        MV('RB Orin (Vault)', ['up', {'opacity': 0}]),
    ]
    backs = [
        P('ROMAN', 'serious', "\\PN cut corners on that bridge when it got hard. If nobody else has the spine to finish this, I'll take the seat."),
        P('ORIN', 'happy', "Wise. Commander Hollis will keep the Foundry Floor clear of interruptions."),
    ]
    scene = [IF('$game_variables[164] == 1 && pf_interlude?(9)', FADEIN + [
        N('Narration', "In the Drafting Vault, Roman finds Dr. Solis's red-ink schematic wired into Magnus's Crucible relays."),
        P('ROMAN', 'shocked', "...Wait. This secondary bypass isn't stabilizing Cogsworth—it vents lethal overload straight into the lower foundry wards!"),
        N('Narration', "Director Orin steps quietly out of the upper shadow."),
        P('ORIN', 'neutral', "Acceptable thermal margin, Roman. The wards can be evacuated in twenty minutes—once the Jewel is bound, nobody freezes again."),
        P('ORIN', 'happy', "Harlan failed the test in Lucent. Velmora needs a Champion with backbone, not sentiment. Stand with me, and the seat is yours."),
        IF('pf_chose?(:ch15_roman_deal, :clean)', clean, backs),
    ] + BLACK + [
        S('pf_interlude_end'),
        SETV(2),
        {'transfer': {'map': 403, 'x': 22, 'y': 31, 'dir': 'up'}},
    ] + FADEIN)]
    t = strips('RB Drafting table', [(x, 10) for x in (11, 12, 13)], INTER9, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev('RB Orin (Vault)', (13, 8), page([]), page(scene, 'ORIN', 'down', cond=INTER9), page(HIDE, cond=AT(2))),
        ev('RB Magnus (Vault)', (11, 8), page([]), page([P('MAGNUS', 'serious', "These are my relays, boy. Speak plainly.")], 'MAGNUS', 'down', cond=INTER9), page(HIDE, cond=AT(2))),
    ] + t


# ---- 403: Strade Works - Foundry Floor — the tag battle & Zekrom Awakens (Scene 15.3) -------------------------------
def foundry_floor():
    tag_needed = 'pf_chose?(:ch15_roman_deal, :backs_orin) && !Prismfall::Tallies.ruin? && !pfm?(:rb_ch15_tag_done)'
    tag = [
        P('HOLLIS', 'serious', "Orders from the Director, \\PN. The Foundry Floor is closed until the Crucible test-fire is complete."),
        P('MAGNUS', 'serious', "Roman made his choice. My city runs on that Crucible—I won't let you wreck it."),
        IF('setBattleRule("field", :FACTORY); TrainerBattle.start(:COMMANDER_HOLLIS, "Hollis", 2, :LEADER_MAGNUS, "Magnus", 50)', [
            S('pfm_set(:rb_ch15_tag_done)'),
            P('MAGNUS', 'angry', "...Fine. Then see for yourself what Solis built under my roof."),
        ]),
    ]
    zekrom = [
        IF(RUIN, [
            N('Narration', "Roman watches from the catwalk as you rip the Iron Plate straight out of the Crucible frame."),
            P('ROMAN', 'serious', "...Look at what you turned into. Fine. Tell Reid and the others I'm meeting them in Underveil."),
        ]),
        SE('Thunder1'), {'wait': 12},
        S('Prismfall::StageTableau.show("pf_stage_ch15_zekrom", 2.6)'),
        N('Narration', "ZEKROM roars across the storm-lit skylight, cobalt tail-turbine igniting the foundry!"),
        S('Prismfall::StageTableau.hide'),
        IF('!' + RUIN, [P('SOLIS', 'shocked', "The Iron Plate core is resonating with the Dragon of Ideals! Contain the arc—NOW!")]),
        IF('Prismfall::Bosses.wild_battle(:ZEKROM_ENGINE)', [
            N('Narration', "Zekrom bursts upward through the shattered glass roof into the storm sky."),
            IF(RUIN,
               [N('Narration', "You pocket the Iron Plate.")],
               [N('Narration', "In the smoke, Dr. Solis escapes with the Iron Plate."),
                N('Narration', "Cogsworth Gym 15 is open. Warden Magnus is waiting.")]),
            SETV(3),
        ]),
    ]
    scene = [IF('$game_variables[164] == 2', [IF(tag_needed, tag), IF('!(' + tag_needed + ')', zekrom)])]
    t = strips('RB Foundry floor', [(x, 29) for x in (21, 22, 23)], AT(2), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(3), through=True))
    return t


def main():
    SL.patch('400_cogsworth.yaml', 400, cogsworth(), tag=TAG)
    SL.patch('405_strade_works_drafting_vault.yaml', 405, drafting_vault(), tag=TAG)
    SL.patch('403_strade_works_foundry.yaml', 403, foundry_floor(), tag=TAG)
    print('story_reboot_ch15: 400, 405, 403 patched cleanly')


if __name__ == '__main__':
    main()
