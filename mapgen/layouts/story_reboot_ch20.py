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
    20.2 Orin's offer -> :ch20_seat (:accept -> Earned Game Over :GO_RB_GILDED_SEAT / :refuse ->
         DIRECTOR_ORIN 1)                                                                     (:rb_ch20_orin_done)
    20.3 StageTableau "pf_stage_ch20_prism_finale" -> The Eighteen (:ARCEUS_FINALE -> Prismfall::Eighteen.battle) ->
         the ending choice (The Open Sky / The Quiet Vigil / The Seven Hearths when Prismfall::Tallies.seven_hearths?)
         -> its ending card -> tailored epilogue (:rb_finale_clear)                                            -> 1
  Ruin: the Desperate Alliance: double RIVAL_TESSA 4 + RIVAL_MILA 4, double RIVAL_REID 6 + RIVAL_ROMAN 6,
    DIRECTOR_ORIN 2 -> the Hollow Jewel: The Eighteen -> RUIN ENDING card (:ruin_ending_clear)                 -> 1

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
              'TESSA': 'Tessa', 'MILA': 'Mila', 'ROMAN': 'Roman', 'JUNO': 'Juno', 'HARLAN': 'Champion Harlan'})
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
        N('Narration', "Seventeen crystalline Type Plate pillars erupt from the fractured marble, driving prismatic beams onto the dais."),
        P('SOLIS', 'serious', "It never mattered who was hiding them. Once the core calls, every Plate in Velmora comes. All seventeen!"),
        P('SOLIS', 'serious', "All Crucible conduits hot! Containment rings locked! Initiating secondary overload—"),
        SE('PC close'), {'wait': 8},
        IF('pf_chose?(:ch15_roman_deal, :clean)', [
            N('Narration', "Half the secondary relays slam offline with a thunderous mechanical clunk!"),
            P('SOLIS', 'shocked', "What?! Who cut the Cogsworth secondary bypass?! My thermal ceiling just halved!"),
            N('Narration', "The arena's overhead PA crackles to life over the whine of dying turbines."),
            P('MAGNUS', 'smug', "Check page four of my own blueprints, Doctor! Told your fixer I'd handle my own relays!"),
            P('MAGNUS', 'happy', "Stadium safety shields are locked up tight, \\PN! Go wreck that machine for Cogsworth!"),
            S('pfm_set(:magnus_crucible_weakened)'),
        ]),
        N('Narration', "Your closest rival vaults onto the cracked marble beside you as Dr. Solis and Ilana step before the core!"),
        P('ILANA', 'serious', "One last wall before Director Orin, Champion. No tricks left—just the finish line."),
        P('ILANA', 'neutral', "We hold this dais together, Doctor!"),
        P('SOLIS', 'serious', "Agreed. Dropping safety governors—full tactical output!"),
        IF(ARENA.strip() + ' Prismfall::Reboot.partner_battle(Prismfall::Reboot.finale_partner, :DOCTOR_SOLIS, "Dr. Solis", 2, :FIXER_ILANA, "Ilana", 4)', [
            S('pfm_set(:rb_ch20_tag_done)'),
            P('SOLIS', 'shocked', "...Output zero. Impossible—even the Prism Arena resonance couldn't hold them..."),
            P('ILANA', 'sad', "...Step back, Doctor. They earned the right to speak to Orin alone."),
            HEAL,
        ]),
    ])]
    offer = [IF('pfm?(:rb_ch20_tag_done) && !pf_chose?(:ch20_seat, :refuse)', [
        N('Narration', "Director Orin Vey steps calmly through the prismatic haze—ivory coat spotless, voice unshaken to the last."),
        P('ORIN', 'neutral', "Congratulations, Champion \\PN. You survived every trial I set—and proved your heart on every road."),
        P('ORIN', 'sad', "Before we raise a single Poké Ball, hear me once without a Directorate mask."),
        P('ORIN', 'neutral', "I watched Saltmere's tides die. I watched Frostwick's winter clinics go dark while the Council argued."),
        P('ORIN', 'neutral', "I watched Ashkaar and Isenmar bury their young over shrinking miracles. I swore I would end that hunger."),
        P('ORIN', 'happy', "Take the Champion's seat beside me, \\PN. Bind the Jewel with me—no more dead tides, no more freezing roofs."),
        P('ORIN', 'happy', "Your heart, my discipline. Seven kingdoms kept warm forever."),
        CH(["Refuse Orin's seat — fight for Velmora's Open Sky", "Accept Director Orin Vey's Gilded Seat"],
           [[S('pf_choose(:ch20_seat, :refuse)')],
            [S('pf_choose(:ch20_seat, :accept)'), S('Prismfall.game_over(:GO_RB_GILDED_SEAT)')]], cancel=0),
    ])]
    orin = [IF('pf_chose?(:ch20_seat, :refuse) && !pfm?(:rb_ch20_orin_done)', [
        P('ORIN', 'happy', "...I knew you'd say that. And a quiet part of me is glad you did."),
        P('ORIN', 'serious', "Then let there be no regrets between us, Champion."),
        P('ORIN', 'serious', "Come—show me whether seven ordinary kingdoms can outlast a god's miracle!"),
        IF(ARENA + 'TrainerBattle.start(:DIRECTOR_ORIN, "Orin", 1)', [
            S('pfm_set(:rb_ch20_orin_done)'),
            P('ORIN', 'sad', "...Even ten years of my finest work falls short of what you built on the road."),
            P('ORIN', 'neutral', "You didn't just win eighteen badges, \\PN. You reminded Velmora it can walk without a leash."),
            N('Narration', "Orin lowers his hand peacefully and releases the Crucible clamps himself."),
            N('Narration', "Above the Prism Arena, the vaulted roof parts into a boundless, living twilight cosmos!"),
            HEAL,
        ]),
    ])]

    def finish_ending(card, flag, prelude, epilogue_beats):
        return prelude + BLACK + ending(card, flag) + FADEIN + epilogue_beats

    open_sky = finish_ending(
        'PF_RB_ENDING_OPEN_SKY', 'rb_ending_open_sky',
        [N('Narration', "You raise your hand and let the Bound Jewel go—returning all seventeen Plates freely to the sky."),
         N('Narration', "Warm seasonal light drifts down over Saltmere's coves, Frostwick's pines, and Gloaming's deep roots.")],
        [N('Narration', "Sunlight warms the salt breeze over Ferrow's Landing."),
         N('Narration', "On the weathered porch, Tessa's brother clicks open his dusty 6-Ball case for the first time in years."),
         N('Narration', "He smiles quietly as Tessa leans against the rail, blaming the sea-wind for her eyes."),
         SE('Cries/LAPRAS'), {'wait': 16},
         N('Narration', "Down on Ferrow's pier, Reid, Tessa, Mila, Roman, and Juno watch a pod of Lapras cross an unchained tide."),
         P('JUNO', 'happy', "Look at that water. Not a chain or a pylon in sight—just tide and open wind."),
         P('MILA', 'happy', "And Gran says Frostwick's chimneys finally smell like pinewood again instead of ozone."),
         P('TESSA', 'happy', "Don't get too misty-eyed. Half of Velmora's still waiting for our new Champion to buy lunch."),
         P('REID', 'happy', "Eighteen badges, one saved world... and I STILL owe you a rematch, Champion!"),
         P('ROMAN', 'smug', "Get in line, scarf-boy. I called first crack at the title."),
         P('REID', 'shocked', "Hey—I met them on this pier first!"),
         N('Narration', "Laughter carries out across Ferrow's harbor beneath an open sky stretching gold from shore to shore.")],
    )
    vigil = finish_ending(
        'PF_RB_ENDING_QUIET_VIGIL', 'rb_ending_quiet_vigil',
        [N('Narration', "You step beside Champion Harlan and Zygarde on Crownhaven's high terrace—accepting the Quiet Vigil."),
         P('HARLAN', 'happy', "Heavy coat to share, Champion. Glad I don't have to watch the horizon alone anymore.")],
        [N('Narration', "Seasons turn gently as Velmora learns to stand without its old crutches. On your first leave south..."),
         N('Narration', "On Ferrow's sunlit porch, Tessa's brother clicks open his dusty 6-Ball case, nodding toward Crownhaven's peaks."),
         SE('Cries/LAPRAS'), {'wait': 16},
         N('Narration', "Down on Ferrow's pier, Reid, Tessa, Mila, Roman, and Juno have kept your exact spot facing the bay."),
         P('MILA', 'happy', "Every time your watch rotates, Champion, these pilings stay reserved for you."),
         P('TESSA', 'happy', "Knew you'd keep the sky steady for us. Don't forget how to take a day off."),
         P('REID', 'happy', "Eighteen badges, a whole region on your watch... and I STILL owe you a rematch, Champion!"),
         P('ROMAN', 'smug', "Get in line, scarf-boy. Champions don't dodge challengers."),
         N('Narration', "Far above the harbor, Crownhaven's prism dome catches the last sunset gold—steady and unbroken.")],
    )
    hearths = finish_ending(
        'PF_RB_ENDING_SEVEN_HEARTHS', 'rb_ending_seven_hearths',
        [N('Narration', "You divide the waning grace cleanly across seven small, independent hearths—one for every kingdom."),
         N('Narration', "Seven distant fires answer across the horizon—warm, unchained, and answering to no single Crown.")],
        [N('Narration', "Salt wind sweeps bright over Ferrow's Landing as seven harbor pennants snap free along the quay."),
         N('Narration', "On the porch, Tessa's brother clicks open his dusty 6-Ball case with a quiet laugh as Tessa wipes her eyes."),
         SE('Cries/LAPRAS'), {'wait': 16},
         N('Narration', "Down on Ferrow's pier, Juno, Tessa, Mila, Reid, and Roman watch Lapras glide across the unchained bay."),
         P('JUNO', 'happy', "Seven hearths, seven charters—and nobody signing anyone else's future ever again."),
         P('TESSA', 'smug', "Took a region of stubborn Wardens, one runaway ferry rookie, and zero gilded thrones."),
         P('MILA', 'happy', "Next Festival's gonna be loud enough to wake Wyrmspine!"),
         P('REID', 'happy', "Eighteen badges, seven free roads... and I STILL owe you a rematch, Champion!"),
         P('ROMAN', 'smug', "Get in line, scarf-boy."),
         N('Narration', "Seven hearth-fires kindle across the evening coast as the tide rolls home free.")],
    )
    o_sky = "The Open Sky — return the Jewel freely to Arceus"
    o_vigil = "The Quiet Vigil — stand guard beside Harlan & Zygarde"
    o_hearths = "The Seven Hearths — divide the grace across seven hearths"
    arceus = [IF('pfm?(:rb_ch20_orin_done)', [
        S('Prismfall::StageTableau.show("pf_stage_ch20_prism_finale", 3.0)'),
        N('Narration', "All seventeen glowing Type Plates rise freely from the pillars, orbiting an eighteenth blank radiance!"),
        N('Narration', "Through the parting aurora descends ARCEUS—answering in three harmonized choirs of six: The Eighteen!"),
        N('Narration', "The Tide. The Eclipse. The Dawn. Every face of Velmora's creation weighs the Champion before it!"),
        S('Prismfall::StageTableau.hide'),
        IF('Prismfall::Bosses.wild_battle(:ARCEUS_FINALE)', [
            N('Narration', "All eighteen facets quiet into one clear, radiant chord across the vault of heaven."),
            N('Narration', "Arceus lowers its golden wheel before you—offering the Bound Jewel freely into your choice."),
            IF('Prismfall::Tallies.seven_hearths?',
               [CH([o_sky, o_vigil, o_hearths], [open_sky, vigil, hearths], cancel=0)],
               [CH([o_sky, o_vigil], [open_sky, vigil], cancel=0)]),
            S('pfm_set(:rb_finale_clear)'),
            SETV(1),
        ]),
    ])]
    return tag + offer + orin + arceus


# ---- Ruin ------------------------------------------------------------------------------------------------------------
def ruin():
    return [
        IF('!pfm?(:rb_ch20_ruin_f1)', [
            N('Narration', "Inside the empty amphitheater beneath the eclipse sky, five figures stand before the Crucible plinth."),
            N('Narration', "Director Orin Vey stands shoulder-to-shoulder with Reid, Tessa, Mila, and Roman."),
            P('ORIN', 'serious', "Funny how history rhymes, \\PN. All five of us spent a year at each other's throats..."),
            P('ORIN', 'angry', "...until you showed us what a real tyrant looks like."),
            P('REID', 'sad', "I gave up everything chasing your shadow—and I'd still rather lose beside them than win like you!"),
            P('TESSA', 'angry', "You aren't touching the Jewel! Not while one of us can still throw a Poké Ball!"),
            P('MILA', 'serious', "We started this circuit together—and we're ending it together if that's what it takes!"),
            P('ROMAN', 'angry', "Shut up and battle, \\PN! Let's finish this!"),
            IF(ARENA + 'TrainerBattle.start(:RIVAL_TESSA, "Tessa", 4, :RIVAL_MILA, "Mila", 4)', [
                S('pfm_set(:rb_ch20_ruin_f1)'),
                P('TESSA', 'sad', "...Don't let them past you, Reid..."),
                HEAL,
            ]),
        ]),
        IF('pfm?(:rb_ch20_ruin_f1) && !pfm?(:rb_ch20_ruin_f2)', [
            N('Narration', "Roman steps in front of Tessa and Mila's fallen line, coat torn, eyes burning cold."),
            P('ROMAN', 'angry', "Told you back in Lumen to bring six real Pokémon. Never thought I'd wish you hadn't."),
            P('REID', 'angry', "One last push, Roman—shoulder to shoulder! For Ferrow's Landing!"),
            IF(ARENA + 'TrainerBattle.start(:RIVAL_REID, "Reid", 6, :RIVAL_ROMAN, "Roman", 6)', [
                S('pfm_set(:rb_ch20_ruin_f2)'),
                P('REID', 'sad', "...Mina... I'm sorry..."),
                HEAL,
            ]),
        ]),
        IF('pfm?(:rb_ch20_ruin_f2) && !pfm?(:rb_ch20_ruin_f3)', [
            N('Narration', "Director Orin Vey steps out alone over the fractured marble—no Mandate behind him, only quiet resolve."),
            P('ORIN', 'serious', "Every road they walked, every dream they carried—and you emptied them all to fill a belt."),
            P('ORIN', 'angry', "If there is one ounce of mercy left in Velmora, it stops you right here!"),
            IF(ARENA + 'TrainerBattle.start(:DIRECTOR_ORIN, "Orin", 2)', [
                S('pfm_set(:rb_ch20_ruin_f3)'),
                P('ORIN', 'sad', "...You won. Look around the stands, Champion. Not a single cheer."),
                HEAL,
            ]),
        ]),
        IF('pfm?(:rb_ch20_ruin_f3)', [
            S('Prismfall::StageTableau.show("pf_stage_ch20_prism_finale", 2.6)'),
            N('Narration', "All seventeen stolen Plates slam forcefully into the Hollow Jewel Crucible with a shriek of fractured glass!"),
            N('Narration', "Under bruised eclipse skies, ARCEUS—The Eighteen—is dragged down to face the usurper alone!"),
            S('Prismfall::StageTableau.hide'),
            IF('Prismfall::Bosses.wild_battle(:ARCEUS_FINALE)', [
                N('Narration', "The eighteen choruses fracture into white silence. Arceus's radiant wheel dims to cold, unmoving stone."),
                N('Narration', "The wind dies completely across Crownhaven."),
            ] + BLACK + [
                S('pfm_card(:PF_RB_ENDING_RUIN, "RUIN ENDING — THE HOLLOW JEWEL")'),
            ] + FADEIN + [
                N('Narration', "No banners stir on the Coronation Plinth. No ferry bell rings down at Ferrow's Landing."),
                N('Narration', "Seventeen Plates hum cold inside the stone at your feet—obedient, airless, and forever still."),
                N('Narration', "You sit alone on the stone throne beneath a motionless, cloudless sky."),
                N('Narration', "No rivals. No music—only distant wind over empty marble."),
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
