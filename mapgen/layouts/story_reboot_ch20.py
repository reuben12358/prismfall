"""Story reboot, Chapter 20 "The Bound Jewel & The Open Sky": story/69_REBOOT_SCRIPT_CH20.md (Canon) and the Ruin finale
story/70_REBOOT_SCRIPT_RUIN_FINALE.md sections 3-4, on the Altar Stage (491).

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

One autorun (STORY_CHAPTER >= 20, V169 RB_CH20_STEP == 0) runs the whole finale; every fight that is won sets a flag,
so a blackout (which carries you off the Altar Stage) replays only what's left when you walk back in.
  Canon:
    20.1 Dr. Solis's overload; Magnus's relay sabotage when :ch15_roman_deal is :clean
         (:magnus_crucible_weakened); the tag battle with Prismfall::Reboot.finale_partner beside you vs DOCTOR_SOLIS 2
         + FIXER_ILANA 4 on :PRISM_ARENA                                                       (:rb_ch20_tag_done)
    20.2 Orin's offer -> WARNING -> :ch20_seat (:accept -> Earned Game Over :GO_RB_GILDED_SEAT / :refuse ->
         DIRECTOR_ORIN 1)                                                                     (:rb_ch20_orin_done)
    20.3 StageTableau "pf_stage_ch20_prism_finale" -> Arceus (:ARCEUS_FINALE) -> the ending choice (The Open Sky /
         The Quiet Vigil / The Seven Hearths when Prismfall::Tallies.seven_hearths?) -> its ending card -> epilogue
         (:rb_finale_clear)                                                                                    -> 1
  Ruin: the Desperate Alliance: double RIVAL_TESSA 4 + RIVAL_MILA 4, double RIVAL_REID 6 + RIVAL_ROMAN 6,
    DIRECTOR_ORIN 2 -> the Hollow Jewel: Arceus -> RUIN ENDING card (:ruin_ending_clear)                       -> 1

    python3 -I layouts/story_reboot_ch20.py && python3 -I build.py 491 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch20'
STEP = 'RB_CH20_STEP'
NAMES.update({'SOLIS': 'Dr. Solis', 'MAGNUS': 'Magnus', 'ILANA': 'Ilana', 'ORIN': 'Director Orin', 'REID': 'Reid',
              'TESSA': 'Tessa', 'MILA': 'Mila', 'ROMAN': 'Roman'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH20_STEP >= n
CH20 = {'var': ['STORY_CHAPTER', 20]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]
ARENA = 'setBattleRule("field", :PRISM_ARENA); '
HEAL = S('$player.heal_party')


def ending(card, flag):
    return [S('pfm_set(:%s)' % flag), S('pfm_card(:%s, "%s")' % (card, card.replace('PF_RB_ENDING_', '').replace('_', ' ')))]


# ---- Canon -----------------------------------------------------------------------------------------------------------
def canon():
    tag = [IF('!pfm?(:rb_ch20_tag_done)', [
        N('Narration', "Seventeen crystalline Type Plate pillars rise out of the fractured marble floor, channeling converging prismatic beams toward the center dais."),
        P('SOLIS', 'serious', "All Crucible conduits hot! Initiating secondary overload—"),
        SE('PC close'), {'wait': 8},
        IF('pf_chose?(:ch15_roman_deal, :clean)', [
            N('Narration', "Half the secondary relays abruptly drop offline with a sharp mechanical clunk!"),
            P('SOLIS', 'shocked', "What?! Who cut the Cogsworth secondary bypass?!"),
            P('MAGNUS', 'smug', "Told your fixer I'd handle my own relays, Doctor! Keep the crowd safe, \\PN!"),
            S('pfm_set(:magnus_crucible_weakened)'),
        ]),
        N('Narration', "Your closest rival vaults onto the marble dais beside you as Dr. Solis and Ilana block the Crucible!"),
        P('ILANA', 'serious', "One last wall before Director Orin, Champion. We finish this together, Doctor!"),
        P('SOLIS', 'serious', "Agreed. Full tactical output!"),
        IF(ARENA.strip() + ' Prismfall::Reboot.partner_battle(Prismfall::Reboot.finale_partner, :DOCTOR_SOLIS, "Dr. Solis", 2, :FIXER_ILANA, "Ilana", 4)',
           [S('pfm_set(:rb_ch20_tag_done)'), HEAL]),
    ])]
    offer = [IF('pfm?(:rb_ch20_tag_done) && !pf_chose?(:ch20_seat, :refuse)', [
        N('Narration', "Director Orin Vey steps calmly through the prismatic haze—ivory coat spotless, voice unshaken to the very last turn."),
        P('ORIN', 'neutral', "Congratulations, Champion \\PN. You survived every trial I set in your path—and proved your heart on every road."),
        P('ORIN', 'happy', "Before we raise a single Poké Ball, hear me once without masks."),
        P('ORIN', 'happy', "Take the Champion's seat beside me. Let us bind the Jewel together—no more dead tides, no more freezing winters, no more wars."),
        "WARNING: Accepting Director Orin Vey's Gilded Seat ends your journey in a gilded cage under the Bound Jewel (Earned Game Over)!",
        CH(["Refuse Orin's seat — fight for Velmora's Open Sky", "Accept Director Orin's Gilded Seat"],
           [[S('pf_choose(:ch20_seat, :refuse)')],
            [S('pf_choose(:ch20_seat, :accept)'), S('Prismfall.game_over(:GO_RB_GILDED_SEAT)')]], cancel=0),
    ])]
    orin = [IF('pf_chose?(:ch20_seat, :refuse) && !pfm?(:rb_ch20_orin_done)', [
        P('ORIN', 'serious', "...I knew you'd say that. And part of me is glad you did."),
        P('ORIN', 'serious', "Come, then—show me whether seven ordinary kingdoms can outlast a god's miracle!"),
        IF(ARENA + 'TrainerBattle.start(:DIRECTOR_ORIN, "Orin", 1)', [
            S('pfm_set(:rb_ch20_orin_done)'),
            P('ORIN', 'sad', "...Even my best work falls short of what you built on the road."),
            N('Narration', "Orin lowers his hand peacefully as the Crucible clamps unlock—and the sky above the Prism Arena opens into a vaulted twilight cosmos!"),
            HEAL,
        ]),
    ])]
    open_sky = ending('PF_RB_ENDING_OPEN_SKY', 'rb_ending_open_sky')
    vigil = ending('PF_RB_ENDING_QUIET_VIGIL', 'rb_ending_quiet_vigil')
    hearths = ending('PF_RB_ENDING_SEVEN_HEARTHS', 'rb_ending_seven_hearths')
    o_sky = "The Open Sky — return the Jewel freely to Arceus"
    o_vigil = "The Quiet Vigil — stand guard beside Harlan & Zygarde"
    o_hearths = "The Seven Hearths — divide the grace across seven hearths"
    epilogue = [
        N('Narration', "Sunlight warms the salt breeze over Ferrow's Landing. On the porch, Tessa's brother clicks open his dusty 6-Ball case for the first time in years."),
        N('Narration', "Down on Ferrow's pier, Reid, Tessa, Mila, Roman, and Juno lean against the pilings, watching a pod of Lapras glide across an unchained tide."),
        P('REID', 'happy', "Eighteen badges, one saved world... and I STILL owe you a rematch, Champion!"),
        P('ROMAN', 'smug', "Get in line, scarf-boy."),
    ]
    arceus = [IF('pfm?(:rb_ch20_orin_done)', [
        S('Prismfall::StageTableau.show("pf_stage_ch20_prism_finale", 3.0)'),
        N('Narration', "All seventeen glowing Type Plates rise freely from the Crucible pillars, orbiting a radiant silhouette descending through the aurora: ARCEUS!"),
        S('Prismfall::StageTableau.hide'),
        IF('Prismfall::Bosses.wild_battle(:ARCEUS_FINALE)', [
            N('Narration', "Arceus lowers its golden wheel before you—offering the Bound Jewel freely into your choice."),
            IF('Prismfall::Tallies.seven_hearths?',
               [CH([o_sky, o_vigil, o_hearths], [open_sky, vigil, hearths], cancel=0)],
               [CH([o_sky, o_vigil], [open_sky, vigil], cancel=0)]),
        ] + BLACK + FADEIN + epilogue + [
            S('pfm_set(:rb_finale_clear)'),
            SETV(1),
        ]),
    ])]
    return tag + offer + orin + arceus


# ---- Ruin ------------------------------------------------------------------------------------------------------------
def ruin():
    return [
        IF('!pfm?(:rb_ch20_ruin_f1)', [
            N('Narration', "Inside the empty amphitheater beneath the eclipse sky, five figures stand before the Crucible plinth—Director Orin Vey side-by-side with Reid, Tessa, Mila, and Roman."),
            P('ORIN', 'serious', "Funny how history rhymes, \\PN. All five of us spent a year at each other's throats..."),
            P('ORIN', 'angry', "...until you showed us what a real tyrant looks like."),
            P('REID', 'sad', "I gave up everything chasing your shadow—and I'd still rather lose beside them than win like you!"),
            P('TESSA', 'angry', "You aren't touching the Jewel!"),
            P('MILA', 'serious', "Not while any of us can still stand!"),
            P('ROMAN', 'angry', "Shut up and battle, \\PN! Let's finish this!"),
            IF(ARENA + 'TrainerBattle.start(:RIVAL_TESSA, "Tessa", 4, :RIVAL_MILA, "Mila", 4)',
               [S('pfm_set(:rb_ch20_ruin_f1)'), HEAL]),
        ]),
        IF('pfm?(:rb_ch20_ruin_f1) && !pfm?(:rb_ch20_ruin_f2)', [
            IF(ARENA + 'TrainerBattle.start(:RIVAL_REID, "Reid", 6, :RIVAL_ROMAN, "Roman", 6)',
               [S('pfm_set(:rb_ch20_ruin_f2)'), HEAL]),
        ]),
        IF('pfm?(:rb_ch20_ruin_f2) && !pfm?(:rb_ch20_ruin_f3)', [
            IF(ARENA + 'TrainerBattle.start(:DIRECTOR_ORIN, "Orin", 2)', [
                S('pfm_set(:rb_ch20_ruin_f3)'),
                P('ORIN', 'sad', "...You won. Look around the stands, Champion. Not a single cheer."),
                HEAL,
            ]),
        ]),
        IF('pfm?(:rb_ch20_ruin_f3)', [
            S('Prismfall::StageTableau.show("pf_stage_ch20_prism_finale", 2.6)'),
            N('Narration', "All seventeen stolen Plates lock forcefully into the Hollow Jewel Crucible—forcing ARCEUS down under eclipse skies!"),
            S('Prismfall::StageTableau.hide'),
            IF('Prismfall::Bosses.wild_battle(:ARCEUS_FINALE)', [
                N('Narration', "Arceus's radiant wheel dims to silent white stone. The wind dies completely across Crownhaven."),
            ] + BLACK + [
                S('pfm_card(:PF_RB_ENDING_RUIN, "RUIN ENDING — THE HOLLOW JEWEL")'),
            ] + FADEIN + [
                N('Narration', "You sit alone on the stone throne beneath a motionless, cloudless sky. No rivals. No music—only distant wind over empty marble."),
                S('pfm_set(:ruin_ending_clear)'),
                SETV(1),
            ]),
        ]),
    ]


def altar_finale():
    scene = [IF('$game_variables[169] == 0', [IF(RUIN, ruin(), canon())])]
    return [
        ev('RB Crucible finale (Altar Stage)', (11, 13), page([]),
           page(scene, cond=CH20, trigger='autorun'),
           page(HIDE, cond=AT(1))),
        ev('RB Orin (Crucible)', (13, 13), page([]),
           page([P('ORIN', 'neutral', "Whenever you're ready, Champion.")], 'ORIN', 'down', cond=CH20),
           page(HIDE, cond=AT(1))),
    ]


def main():
    SL.patch('491_temple_arena_altar_stage.yaml', 491, altar_finale(), tag=TAG)
    print('story_reboot_ch20: 491 patched cleanly')


if __name__ == '__main__':
    main()
