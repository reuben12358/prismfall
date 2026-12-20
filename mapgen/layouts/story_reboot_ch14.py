"""Story reboot, Chapter 14 "The Quiet Vigil": story/63_REBOOT_SCRIPT_CH14.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V163 RB_CH14_STEP, Cap 78, Ysolde Gym 14):
  0 Lantern Hospice (384): Ysolde's hospice (Canon). Ruin: the hospice door on Gravenmoor (380) is barred
    and Ysolde turns you away on the step                                                             -> 1
  1 Gravenmoor Gym 14 (394, Ysolde): badge hook in 053_StoryReboot.rb                                 -> 2
  2 Giratina's Reverse Depths (806): StageTableau "pf_stage_ch14_giratina" -> Canon: the rift's question
    (flavour only) / Ruin: Giratina by force -> Giratina boss (:GIRATINA_DEPTHS) -> Ruin: RIVAL_JUNO 7   -> 3 (V102 = 15)

Side content:
  - Travelling Octave #6 (Glaceon Specialist, Gravenmoor 380) -> Gift Eevee + every banked stone
    (Prismfall::Reboot.octave_payoff!).

    python3 -I layouts/story_reboot_ch14.py && python3 -I build.py 380 384 806 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch14'
STEP = 'RB_CH14_STEP'
NAMES.update({'YSOLDE': 'Ysolde', 'JUNO': 'Juno', 'TESSA': 'Tessa'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH14_STEP >= n
CH14 = {'var': ['STORY_CHAPTER', 14]}


# ---- 384: Lantern Hospice — Ysolde's Hospice (Scene 14.1, Canon) ----------------------------------------------------
def hospice():
    tessa_warm = [
        N('Narration', "By the misty doorway, Tessa wrings cold moor-fog from her scarf, boots caked in pale peat."),
        P('TESSA', 'neutral', "Glad you made it through the fog, \\PN. Half the trail-markers out on Downflame Road vanished overnight."),
        P('TESSA', 'serious', "I followed Orin's survey flags all the way to the Barrow steps—and found out his teams won't go near the arch."),
        N('Tessa', "Whatever sleeps beneath Gravenmoor actually scares the Directorate. Which tells me we're in the right place."),
        P('TESSA', 'happy', "Win Ysolde's badge and steady your squad. I'll keep an eye on the moor road till you're back."),
    ]
    tessa_cool = [
        N('Narration', "By the misty doorway, Tessa shakes rain from her notebook, looking up with cool, unblinking grit."),
        P('TESSA', 'serious', "Don't look surprised, \\PN. We don't have to walk together to chase the same ghosts through this fog."),
        N('Tessa', "Directorate scouts turned back from the Barrow steps an hour ago. Whatever's down there rattled them badly."),
        P('TESSA', 'neutral', "Earn Ysolde's badge and see for yourself. Just don't expect me to cover your flank on the way out."),
    ]
    scene = [IF('$game_variables[163] == 0', [
        N('Narration', "Paper lanterns drift softly beside low cots where wild Ghost and Ice Pokémon rest, shivering in quiet warmth."),
        N('Narration', "Warden Ysolde lowers a brass censer, her voice as unhurried as candlelight in a stone nave."),
        P('YSOLDE', 'neutral', "Step softly, \\PN. Leave the iron clamor of Cragholm on the threshold."),
        N('Ysolde', "Every tremor from Lake Rime and Darkglass rings through Antumbra like a cracked bell."),
        P('YSOLDE', 'sad', "Crownhaven speaks of the seventeen Plates like weapons, or fuel, or crowns."),
        N('Ysolde', "Here, we sit in the dark beside the creatures who feel each seam tear open."),
        P('YSOLDE', 'neutral', "Another traveller wandered in out of the moor mist an hour ago—stubborn boots, ink-stained sleeves."),
        IF('pfm?(:rb_tessa_split)', tessa_cool, tessa_warm),
        P('YSOLDE', 'happy', "The living always hurry so loudly through fog. Meet me inside the Hollow Cathedral when your lantern is steady."),
        N('Ysolde', "Let the quiet test whether you carry anger, \\PN—or care."),
        SETV(1),
    ])]
    later = [P('YSOLDE', 'neutral', "The Hollow Cathedral waits north of the plaza, \\PN. Listen to the bells before you knock.")]
    return [
        ev('RB Ysolde (Hospice)', (14, 11),
           page([]),
           page(scene, 'YSOLDE', 'down', cond=CH14, trigger='autorun'),
           page(later, 'YSOLDE', 'down', cond=AT(1)),
           page(HIDE, cond=AT(2))),
    ]


# ---- 380: Gravenmoor — the barred hospice door (Ruin) & Travelling Octave #6 ---------------------------------------
def gravenmoor():
    barred = [IF(RUIN, [
        IF('$game_variables[163] == 0', [
            N('Narration', "The hospice latch slides shut from within. Through the narrow shutter, Ysolde's gaze is cold as winter glass."),
            P('YSOLDE', 'angry', "Every paper lamp inside dimmed the moment your shadow crossed the flagstones, \\PN."),
            N('Ysolde', "My patients curl under their cots when stolen Plates rattle on your belt."),
            P('YSOLDE', 'serious', "This roof shelters the bruised—not the hand that bruises them. My hospice is closed to you."),
            P('YSOLDE', 'angry', "If you want Badge Fourteen, come to the Hollow Cathedral. Take your match and leave Gravenmoor to its dead."),
            SETV(1),
        ], [N('Narration', "The Lantern Hospice door is barred from inside. Not even the paper lamps flicker.")]),
        BACK,
    ])]
    octave = [IF('pfm?(:rb_octave6_done)',
                 [N('Octave Singer (Frost)', "Six voices sung in harmony, and six stones paid in full!"),
                  N('Octave Singer (Frost)', "Raise that Eevee boldly, \\PN—the final two Octaves wait in Underveil and the Gloamwood.")],
                 [N('Octave Singer (Frost)', "Meadow, marsh, cinder, tide, gale... five chords carried across Velmora to this frosty stone."),
                  N('Octave Singer (Frost)', "Snow on a graveyard sings the clearest note of all. Can your team keep time with my Glaceon?"),
                  CH(['Accept the Frost test.', 'Not yet.'],
                     [[IF('Prismfall::Reboot.wild_pair([[:GLACEON, 77, 0]], :SNOWY_MOUNTAIN)',
                          [SE('Item get'),
                           N('Octave Singer (Frost)', "Magnificent! A flawless frost-tempo—even the moor-fog hushed to hear that cadence!"),
                           N('Octave Singer (Frost)', "The Travelling Octave's sixth voice keeps its oldest promise. Hold out your hands, \\PN—"),
                           N('Octave Singer (Frost)', "This Eevee has waited across six kingdoms for a trainer who truly listens!"),
                           S('Prismfall::Reboot.octave_payoff!'),
                           N('Octave Singer (Frost)', "And every single Evolution Stone our singers banked along your journey pours into your pack at once!"),
                           N('Octave Singer (Frost)', "Give it a stone, walk it under moonlight, or let it choose its own sky. You earned every note!"),
                           S('pfm_set(:rb_octave6_done)')],
                          [N('Octave Singer (Frost)', "The frost outlasted your rhythm. Warm your hands by a lantern and try again.")])],
                      [N('Octave Singer (Frost)', "No rush. The snow holds its note until you're ready.")]], cancel=1)])]
    return [
        ev('RB Hospice door (barred)', (65, 37),
           page([], through=True),
           page(barred, cond=CH14, trigger='touch', through=True)),
        ev('RB Octave #6 (Frost)', (31, 34), page([]), page(octave, 'trainer_OCTAVE_SINGER', 'down', cond=CH14)),
    ]


# ---- 806: Giratina's Reverse Depths — the Mirror Trial (Scene 14.2) -------------------------------------------------
def reverse_depths():
    done = [SETV(3), {'var': ['STORY_CHAPTER', 15]}]
    canon = [
        N('Narration', "Gravity tilts without a whisper. Shattered gothic arches drift upside-down across a violet-black sky."),
        N('Narration', "Above the obsidian altar hangs the fractured amethyst Spooky Plate—untouched, humming like a held breath."),
        S('Prismfall::StageTableau.show("pf_stage_ch14_giratina", 2.6)'),
        N('Narration', "The stillness parts like dark water. GIRATINA glides out of the distortion rift, crimson eyes fixed on yours."),
        S('Prismfall::StageTableau.hide'),
        N('Echo of the Rift', "No Directorate drums follow you here. No cheering crowd. Only the mirror between what broke and what remains."),
        N('Echo of the Rift', "Do you carry fourteen Badges to mend Velmora—or only to break the man who would cage it?"),
        CH(["For Velmora—even if the miracles fade gently.", "For every friend and town caught between the Plates."],
           [[S('pfm_set(:rb_ch14_rift_velmora)'),
             N('Echo of the Rift', "Then walk without fear of a quieter world. Even fading light still warms the hands that hold it.")],
            [S('pfm_set(:rb_ch14_rift_friends)'),
             N('Echo of the Rift', "Then remember every name you swore to shelter—for a mirror remembers what a crown forgets.")]], cancel=0),
        N('Narration', "Giratina lowers its bone-gold crest—not in wrath, but in solemn, crushing weight. Prove your answer in silence."),
        IF('Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)', [
            N('Narration', "The drifting arches settle. Defeated cleanly, Giratina bows its vast head once toward you."),
            N('Narration', "Shadow folds cleanly around the Spooky Plate and draws it deep into the rift—sealed beyond Orin's reach forever."),
        ] + done),
    ]
    juno = [
        N('Narration', "As you wrench the Spooky Plate free, footsteps echo wildly across the inverted stone behind you!"),
        N('Narration', "Juno sprints out of the Barrow portal—coat frost-bitten, breathless, tears shining in the violet glow!"),
        P('JUNO', 'angry', "STOP! \\PN—I rode all the way from Verdance hoping every single rumor was a lie!"),
        P('JUNO', 'sad', "Everyone told me you shattered Lucent's throne. I told them they were wrong—I told them I *knew* you!"),
        N('Juno', "Remember Windfall Row?! Remember laughing about who'd hit Crownhaven's gate first?!"),
        P('JUNO', 'angry', "Look at your hands, \\PN! Put down the Spooky Plate—or you're going straight through ME!"),
        IF('setBattleRule("field", :HOLLOW_CATHEDRAL); TrainerBattle.start(:RIVAL_JUNO, "Juno", 7)', [
            P('JUNO', 'crying', "...I couldn't stop you. Even with everything I learned since Ferrow's Landing..."),
            P('JUNO', 'sad', "Go on, then. Take the Spooky Plate. Take all of them... Just don't look back at me."),
            N('Narration', "You step past Juno's kneeling Tsareena toward the silent rift."),
        ] + done),
    ]
    ruin = [
        IF('!pfm?(:rb_ch14_ruin_giratina)', [
            N('Narration', "The Reverse Depths hang in breathless silence—until you drive straight into the amethyst ward by force!"),
            S('Prismfall::StageTableau.show("pf_stage_ch14_giratina", 2.6)'),
            N('Narration', "Glass fractures across thin air! GIRATINA lunges from the rift with a silent, furious roar!"),
            S('Prismfall::StageTableau.hide'),
            IF('Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)', [S('pfm_set(:rb_ch14_ruin_giratina)')]),
        ]),
        IF('pfm?(:rb_ch14_ruin_giratina)', juno),
    ]
    scene = [IF('$game_variables[163] == 2', [IF(RUIN, ruin, canon)])]
    t = strips('RB Mirror trial', [(x, 24) for x in (25, 26, 27, 28)], AT(2), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(3), through=True))
    return t


def main():
    SL.patch('384_lantern_hospice.yaml', 384, hospice(), tag=TAG)
    SL.patch('380_gravenmoor.yaml', 380, gravenmoor(), tag=TAG)
    SL.patch('806_giratinas_reverse_depths.yaml', 806, reverse_depths(), tag=TAG)
    print('story_reboot_ch14: 384, 380, 806 patched cleanly')


if __name__ == '__main__':
    main()
