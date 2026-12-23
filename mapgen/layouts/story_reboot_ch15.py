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
        N('Narration', "Commander Hollis's iron barricades ring Strade Works while furnace-steam roars behind the soot-black glass."),
        N('Narration', "Roman steps down from the gantry with arms folded, sharp-eyed and coiled like a steel spring."),
        P('ROMAN', 'serious', "Look who finally crawled out of Antumbra's fog. Thought Ysolde's ghosts might've slowed you down."),
        N('Roman', "Magnus let Dr. Solis bolt Orin's Crucible core straight onto Cogsworth's Iron Plate inside."),
        P('ROMAN', 'smug', "Don't look shocked—Magnus doesn't love Crownhaven. He just loves furnaces that don't starve for a century."),
        P('ROMAN', 'neutral', "And Director Orin just invited me up to the Drafting Vault with a shiny brass chair and a neat pitch."),
        P('ROMAN', 'serious', "Before I walk in there and give him my answer, I want one honest metric—not Tessa's notes or Reid's guilt."),
        N('Roman', "Show me what you're actually fighting for, \\PN. No speeches. Full six-on-six right here on the iron!"),
        IF('setBattleRule("field", :FACTORY); setBattleRule("canLose"); TrainerBattle.start(:RIVAL_ROMAN, "Roman", 3)',
           [S('pfm_set(:rb_ch15_beat_roman)'),
            P('ROMAN', 'deadpan', "...Huh. Not a single wasted turn. Fine—you actually mean every word of it."),
            P('ROMAN', 'smug', "Wait outside the gate, \\PN. I've got an appointment upstairs to ruin.")],
           [P('ROMAN', 'smug', "All conviction, half a tempo too slow. That's what I thought—stay behind the barricades.")]),
        S('pf_choose(:ch15_roman_deal, (Prismfall::Tallies.roman_clean? && pfm?(:rb_ch15_beat_roman)) ? :clean : :backs_orin)'),
        S('$player.heal_party'),
    ] + BLACK + [
        S('pfm_card(:PF_RB_ROMAN_CARD, "SIDE STORY — STRADE WORKS FOUNDRY", "ROMAN")'),
        S('pf_interlude_start(9)'),
        SETV(1),
        {'transfer': {'map': 405, 'x': 12, 'y': 16, 'dir': 'up'}},
    ] + FADEIN
    ruin = [
        N('Narration', "Commander Hollis and Roman block the Strade Works gantry shoulder-to-shoulder—united against you!"),
        P('HOLLIS', 'angry', "Cogsworth is sealed against you, \\PN. You aren't tearing another Plate out of Velmora!"),
        P('ROMAN', 'angry', "Never thought I'd share a barricade with a Mandate brass-hat..."),
        P('ROMAN', 'deadpan', "Congratulations, \\PN. You actually managed to make Hollis the reasonable option!"),
        IF('setBattleRule("field", :FACTORY); TrainerBattle.start(:COMMANDER_HOLLIS, "Hollis", 2, :RIVAL_ROMAN, "Roman", 4)', [
            P('HOLLIS', 'angry', "Tch—barricade's breached! Alert the Foundry Floor!"),
            N('Narration', "You force your way past both downed teams straight into Strade Works."),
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
        N('Narration', "Roman studies the red-ink annex for one silent beat—then snaps the binder shut."),
        P('ROMAN', 'deadpan', "...Pass."),
        P('ORIN', 'shocked', "Excuse me?"),
        P('ROMAN', 'smug', "You heard me. If I want the Champion's chair, I'll take it on the bracket—not after you clear \\PN out of my lane."),
        P('ROMAN', 'serious', "And more than that—I despise sloppy math. Anyone writing off three housing blocks as 'thermal margin' is a hack."),
        N('Narration', "Roman slides the steel-clipped folder across the table straight to Warden Magnus in the doorway."),
        P('ROMAN', 'serious', "Read page four, Magnus. Your shiny new partner wired your own city to fry."),
        P('MAGNUS', 'angry', "...Well, well. Dr. Solis swore up and down she only touched the main busbar."),
        P('MAGNUS', 'deadpan', "Never trust a shiny theorist with a soldering iron. You call this 'stabilizing' my wards, Director?"),
        P('ORIN', 'neutral', "Careful, Warden. Strade Works already signed the Mandate charter."),
        P('MAGNUS', 'smug', "And *my* hands poured every conduit under this floor, Director. I know these relays blindfolded."),
        N('Magnus', "Good luck guessing which secondary breaker I 'accidentally' cross-wire when the real test comes."),
        P('MAGNUS', 'serious', "Thank you, boy. Keep walking straight—you've got sharper eyes than half my foremen."),
        MV('RB Orin (Vault)', ['up', {'opacity': 0}]),
    ]
    backs = [
        N('Narration', "Roman's jaw tightens as he stares down at the red-ink schematics, closing the folder slowly."),
        IF('Prismfall::Tallies.roman_clean?', [P('ROMAN', 'serious', "I watched \\PN play it straight all year, and lose to me anyway. Clean hands don't finish anything.")],
           [P('ROMAN', 'serious', "I watched \\PN bend the rules on that bridge the second it got personal. Everyone preaches clean hands till it hurts.")]),
        P('ROMAN', 'deadpan', "If nobody else on this circuit has the spine to finish the job, fine. Evacuate those blocks—and I'll take the seat."),
        P('ORIN', 'happy', "A refreshing lack of theatrics. Commander Hollis will keep the Foundry Floor clear of interruptions."),
        P('MAGNUS', 'serious', "...Hmph. Don't mistake my silence for applause, Director. Just keep my turbines standing."),
    ]
    scene = [IF('$game_variables[164] == 1 && pf_interlude?(9)', FADEIN + [
        N('Narration', "Inside the oil-scented Drafting Vault, Roman pulls back a canvas tarp over Dr. Solis's red-ink Crucible annex."),
        P('ROMAN', 'shocked', "...Hold on. Page four isn't a load-balancer at all!"),
        N('Roman', "This secondary bypass vents lethal thermal overload straight into Cogsworth's lower foundry wards!"),
        N('Narration', "Quiet footsteps echo from the upper catwalk as Director Orin steps out of the iron shadow."),
        P('ORIN', 'neutral', "Acceptable thermal margin, Roman. The lower blocks clear in twenty minutes."),
        N('Director Orin', "Once the Bound Jewel locks, no Velmoran furnace will ever starve through winter again."),
        P('ORIN', 'serious', "Harlan failed the test in Lucent because he mistook sentiment for stewardship. Velmora needs spine, not apologies."),
        P('ORIN', 'happy', "You have clarity and zero illusions. Stand with the Mandate, and the Champion's seat is yours before the Equinox."),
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
        ev('RB Magnus (Vault)', (11, 8), page([]),
           page([P('MAGNUS', 'serious', "Touch my calipers without asking, boy, and I'll weld your boots down. These are my relays—speak plainly.")],
                'MAGNUS', 'down', cond=INTER9),
           page(HIDE, cond=AT(2))),
    ] + t


# ---- 403: Strade Works - Foundry Floor — the tag battle & Zekrom Awakens (Scene 15.3) -------------------------------
def foundry_floor():
    tag_needed = 'pf_chose?(:ch15_roman_deal, :backs_orin) && !Prismfall::Tallies.ruin? && !pfm?(:rb_ch15_tag_done)'
    tag = [
        P('HOLLIS', 'serious', "Orders from the Director, \\PN. The Foundry Floor is sealed until Solis completes the Crucible test-fire."),
        P('MAGNUS', 'serious', "Roman made his call, kid, and my foundries keep ten thousand Cogsworth families fed."),
        P('MAGNUS', 'angry', "I won't let some touring challenger wreck my grid on a hunch. Step off my steel—or prove you can break it!"),
        IF('setBattleRule("field", :FACTORY); TrainerBattle.start(:COMMANDER_HOLLIS, "Hollis", 2, :LEADER_MAGNUS, "Magnus", 50)', [
            S('pfm_set(:rb_ch15_tag_done)'),
            P('MAGNUS', 'deadpan', "...Hmph. Built like an anvil, aren't you? Fine—go see what Solis actually bolted under my roof."),
        ]),
    ]
    zekrom = [
        IF(RUIN, [
            N('Narration', "High on the iron catwalk, Roman watches in grim disgust as you tear the Iron Plate straight out of the Crucible frame."),
            P('ROMAN', 'serious', "...Look at what you turned into. Not a Champion—just a louder Orin."),
            P('ROMAN', 'angry', "Fine. I'm done waiting on miracles. Tell Reid and the others I'm meeting them in Underveil."),
        ]),
        SE('Thunder1'), {'wait': 12},
        N('Narration', "Every transformer in Strade Works screams—cobalt arcs whipping across the rafters as the Iron Plate shears loose!"),
        S('Prismfall::StageTableau.show("pf_stage_ch15_zekrom", 2.6)'),
        N('Narration', "Glass shatters overhead! ZEKROM crashes into the storm-lit foundry, cobalt tail-turbine roaring over the furnaces!"),
        S('Prismfall::StageTableau.hide'),
        IF('!' + RUIN, [
            P('SOLIS', 'shocked', "Magnificent—no, the voltage spike is off the chart! The Iron Plate core is resonating with the Dragon of Ideals!"),
            P('SOLIS', 'panic', "Someone ground that arc before it melts the entire Crucible housing—NOW!"),
        ]),
        IF('Prismfall::Bosses.wild_battle(:ZEKROM_ENGINE)', [
            N('Narration', "With a thunderclap rattling every rivet in Cogsworth, Zekrom blasts up through the broken skylight into the storm!"),
            IF(RUIN,
               [N('Narration', "You pry the white-hot Iron Plate free of the scorched cradle and drop it into your pack.")],
               [N('Narration', "Through the ozone haze, Dr. Solis snatches the cooling Iron Plate into a lead case and bolts for the freight lift."),
                N('Narration', "Across the smoking floor, Warden Magnus leans on a bent girder, grim-faced and waiting. Cogsworth Gym 15 is open.")]),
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
