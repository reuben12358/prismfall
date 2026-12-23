"""Story reboot, Chapter 13 "Deep Seam, Living Stone": story/62_REBOOT_SCRIPT_CH13.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V162 RB_CH13_STEP, Cap 74, Bastian Gym 13):
  0 Cragholm Lift Galleries (363): Bastian holds the refugee lifts (Canon welcome / Ruin cold)         -> 1
  1 Cragholm Gym 13 (373, Bastian): badge hook in 053_StoryReboot.rb                                  -> 2
  2 Darkglass Mine B1F (785): Ilana's raid (FIXER_ILANA 2, Volcanic) -> StageTableau
    "pf_stage_ch13_groudon" -> Groudon boss (:GROUDON_UNDERSANDS)                                     -> 3 (V102 = 14)

Side road:
  - Bone-Carters' Camp (930): the White Banner escort (ASHKAAR_SOLDIER_M "Sled-Raider", Lv 75-78) ->
    pfm_set(:sq_bone_carters_banner_done); Ch18 reads it through Prismfall::Tallies.astrid_respect?.

Note: the script asks for Field :SUPERHEATED, which FieldEffects never registers; :VOLCANIC is the registered match.

    python3 -I layouts/story_reboot_ch13.py && python3 -I build.py 363 785 930 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch13'
STEP = 'RB_CH13_STEP'
NAMES.update({'BASTIAN': 'Bastian', 'ILANA': 'Ilana', 'REID': 'Reid'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH13_STEP >= n
CH13 = {'var': ['STORY_CHAPTER', 13]}


# ---- 363: Cragholm - Lift Galleries — Bastian Holds the Refugee Lifts (Scene 13.1) ----------------------------------
def lift_galleries():
    canon = [
        N('Narration', "Refugees from Ossaria's war-front pack the iron lift landings while rusted hoist chains groan overhead."),
        N('Narration', "Warden Bastian braces a jammed cable-winch with one broad forearm, shouting calmly over the din."),
        P('BASTIAN', 'serious', "Easy now, folks! These cables hauled three hundred tons of iron before the Mandate had a name."),
        N('Bastian', "They'll hold your carts, your goats, and your uncle's tea kettle—just stop leaning on the brake!"),
        N('Refugee', "Warden, the east cage is creaking—and someone's coming down the Spinefall stairs!"),
        P('BASTIAN', 'neutral', "Eh? Speak to my right side, lad! Left ear stayed down in Seam Four when I was your age!"),
        P('BASTIAN', 'happy', "Hah! \\PN! Heard Orin plastered fugitive notices across Zenith with your face on 'em."),
        N('Bastian', "Good! They spelled my name wrong on the last safety citation, too. Might frame yours beside it."),
        P('BASTIAN', 'serious', "Jokes aside... word reached us from Lucent. Harlan's hurt, the glass throne's down, and Orin's running hot."),
        N('Bastian', "Half the Dune road is pouring into Cragholm looking for roof-stone thick enough to wait out a war."),
        P('BASTIAN', 'neutral', "Rock's patient, \\PN. Empires shout themselves hoarse; granite just waits for 'em to run out of breath."),
        N('Bastian', "Orin thinks if he hammers Velmora hard enough, it'll sit still. Every miner knows what a hammered fault does."),
        P('BASTIAN', 'happy', "Step into Cragholm Gym when you're ready for Badge Thirteen. Show me if your footing holds on real shale."),
        P('BASTIAN', 'serious', "Then we talk business—the lower seam under Darkglass Mine's been humming wrong since dawn."),
    ]
    ruin = [
        N('Narration', "The lift landing falls dead quiet as you step onto the iron grating. Bastian does not let go of the winch."),
        P('BASTIAN', 'angry', "My left ear's half-gone, kid, and even I can hear Lucent's stolen Mind Plate screaming in your pack."),
        N('Bastian', "You've got nerve bringing that rattle onto my decks while Ossaria's refugees are catching their breath."),
        P('BASTIAN', 'serious', "League law says a challenger gets a badge match. Fine—I'll meet you on the Cragholm shale."),
        P('BASTIAN', 'angry', "Don't ask for soup, blankets, or a hand on the stairs after. Rock's patient, \\PN—and it remembers who cracked it."),
    ]
    scene = [IF('$game_variables[162] == 0', [IF(RUIN, ruin, canon), SETV(1)])]
    wait_gym = [IF(RUIN,
                   [P('BASTIAN', 'angry', "Arena's down the hall. Take your match and get off my lifts.")],
                   [P('BASTIAN', 'serious', "Cragholm Gym's open, \\PN. Badge Thirteen first—then we check why Darkglass is groaning.")])]
    bells = [IF(RUIN,
                [P('BASTIAN', 'angry', "Seismic bells just blew out under Darkglass Mine. If that's your doing, I swear on the bedrock—"),
                 P('BASTIAN', 'angry', "...Go. My miners are already hauling out. Pray the roof's kinder to you than Lucent was.")],
                [P('BASTIAN', 'happy', "Hard as bedrock, kid—and not a minute too soon! Wait—hear that brass clanging?!"),
                 P('BASTIAN', 'serious', "If *I* can hear the seismic bells from Seam Six, half of Darkglass is already shaking loose!"),
                 N('Bastian', "Someone's running heavy bore-drills straight into the Stone Plate vein beneath the refugee galleries!"),
                 P('BASTIAN', 'angry', "Take the seam passage down to B1F—hurry! I'll hold these lift cables till my arms snap!")])]
    t = strips('RB Lift landing', [(x, 9) for x in (23, 24, 25)], CH13, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev('RB Bastian (Lifts)', (24, 10),
           page([]),
           page(scene, 'BASTIAN', 'down', cond=CH13),
           page(wait_gym, 'BASTIAN', 'down', cond=AT(1)),
           page(bells, 'BASTIAN', 'down', cond=AT(2)),
           page(HIDE, cond=AT(3))),
    ] + t


# ---- 785: Darkglass Mine B1F — Ilana's Raid & Groudon Awakens (Scene 13.2) ------------------------------------------
def darkglass_b1f():
    groudon = [
        {'wait': 10},
        IF('Prismfall::Bosses.wild_battle(:GROUDON_UNDERSANDS)', [
            N('Narration', "With a deep, subterranean groan, Groudon sinks back into the cooling obsidian cauldron."),
            N('Narration', "The blinding heat ebbs from the chamber walls as the fractured basalt settles into silence."),
            IF(RUIN,
               [N('Narration', "You pry the Stone Plate free from its steaming basalt cradle and drop it into your pack."),
                N('Narration', "Above you, the empty lift cables swing in the dark.")],
               [N('Narration', "Bastian's miners pour down the seam with iron jacks and wet-cloth lanterns, cheering as they brace the arch."),
                N('Narration', "The Stone Plate rests intact in Cragholm's keeping—beyond Orin's reach.")]),
            SETV(3),
            {'var': ['STORY_CHAPTER', 14]},
        ]),
    ]
    canon = [
        N('Narration', "Air thick with sulfur and hot copper pours through Darkglass B1F as Directorate diamond-bores scream into the rock."),
        N('Narration', "Ilana stands coolly above a glowing magma fissure, timing the drills biting around the Stone Plate's basalt cradle."),
        P('ILANA', 'neutral', "Right on schedule, \\PN. Lucent's glass barely cooled and you're already climbing into the next shaft."),
        N('Ilana', "Tell me honestly—do you think you're saving Velmora, or only dragging out the winter?"),
        IF('pf_chose?(:ch8_reids_bridge, :let_cross)', [
            N('Narration', "Up by the refugee bulkhead, Reid goes pale as a slab of hot slag shears loose—missing two miners by inches!"),
            P('REID', 'panic', "Ilana—CUT THE BORE! Those aren't empty galleries—there are kids on the lift deck right above us!"),
            P('ILANA', 'serious', "Structural tolerance holds for ninety more seconds, Reid. Hold your post and stop shouting."),
            P('REID', 'angry', "Ninety seconds?! Look at the ceiling struts—they're bending!"),
        ]),
        SE('Earth4'), {'wait': 12},
        N('Narration', "A sound deeper than any drill rolls up from beneath the mountain—like an entire continent turning in its sleep."),
        S('Prismfall::StageTableau.show("pf_stage_ch13_groudon", 2.5)'),
        N('Narration', "Molten crimson fissures split the vault floor! GROUDON rises out of the magma cauldron in blinding volcanic heat!"),
        S('Prismfall::StageTableau.hide'),
        P('ILANA', 'shocked', "...Impossible. Dr. Solis's readings swore this caldera had been dormant for three centuries!"),
        P('ILANA', 'serious', "That tremor isn't our drill. Stand back, \\PN—we're settling this before the vault drops!"),
        IF('setBattleRule("field", :VOLCANIC); TrainerBattle.start(:FIXER_ILANA, "Ilana", 2)', [
            P('ILANA', 'angry', "...Enough! Abort extraction! Leave the Stone Plate—every unit up the north shaft before the ceiling goes!"),
            MV('RB Ilana (Darkglass)', ['up', 'up', {'opacity': 0}]),
            IF('pf_chose?(:ch8_reids_bridge, :let_cross)', [
                N('Narration', "Reid stares at the empty tunnel where Ilana vanished, his fists shaking at his sides."),
                P('REID', 'angry', "She didn't even look up to see if those miners got clear... Not a single word."),
                P('REID', 'sad', "I bought her whole speech on the Ironway Bridge. Never again. Tell Tessa I'm done."),
            ]),
            N('Narration', "Above the glowing chasm, Groudon roars—turning its blazing gaze straight onto you!"),
        ] + groudon),
    ]
    ruin = [
        N('Narration', "You shove the mining bore's throttle past the redline yourself, driving steel straight into the Stone Plate cradle!"),
        N('Narration', "Ilana and Bastian's miners rush into the chamber from opposite tunnels—enemies forced onto the same side to stop you!"),
        P('ILANA', 'shocked', "Stop—you're over-pressurizing the caldera shelf! Even Orin wouldn't wake what sleeps beneath Darkglass!"),
        P('BASTIAN', 'angry', "Back off that throttle, \\PN! You'll drop the whole mountain on those refugees!"),
        P('ILANA', 'angry', "I won't let a fanatic bury this entire seam! Out of my way!"),
        IF('setBattleRule("field", :VOLCANIC); TrainerBattle.start(:FIXER_ILANA, "Ilana", 2)', [
            P('ILANA', 'shocked', "Tch—get the miners back up the shaft! The shelf is shearing!"),
            MV('RB Ilana (Darkglass)', ['up', 'up', {'opacity': 0}]),
            SE('Earth4'), {'wait': 12},
            S('Prismfall::StageTableau.show("pf_stage_ch13_groudon", 2.4)'),
            N('Narration', "Obsidian splits wide! GROUDON erupts from the magma floor to defend the deep seam!"),
            S('Prismfall::StageTableau.hide'),
        ] + groudon),
    ]
    scene = [IF('$game_variables[162] == 2', [IF(RUIN, ruin, canon)])]
    t = strips('RB Darkglass vault', [(x, 18) for x in (25, 26, 27, 28)], AT(2), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(3), through=True))
    return [
        ev('RB Ilana (Darkglass)', (27, 15), page([]), page(scene, 'ILANA', 'down', cond=AT(2)), page(HIDE, cond=AT(3))),
    ] + t


# ---- 930: Bone-Carters' Camp — the White Banner escort (side road; Ch18's ceasefire reads it) ----------------------
def bone_carters():
    talk = [IF('pfm?(:sq_bone_carters_banner_done)',
               [N('Caravan-mother', "The White Banner flies over every sled we run now, patched canvas and all."),
                N('Caravan-mother', "Isenmar spears dip when they see it, and even Ashkaar's raiders think twice—thanks to you.")],
               [N('Caravan-mother', "Three medical sleds, two whining axles, and a cratered strip of sand between Isenmar and Ashkaar."),
                N('Caravan-mother', "Normally folks respect a red-cross tarp, except Ashkaar sled-raiders shoot first and learn to read after lunch."),
                N('Caravan-mother', "Ride escort to the far dune, keep the raiders off our splints, and the White Banner is yours."),
                N('Caravan-mother', "Captain Astrid honours it without blinking. Half of Ashkaar's medics do too, when their captains aren't looking."),
                CH(['Escort the medical sleds.', 'Not yet.'],
                   [[N('Caravan-mother', "Hah—now that's good sense! Grab a rail, keep your head low, and hang on when we hit the ridge!"),
                     SE('Door enter')] + [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}, {'tone': [0, 0, 0, 0, 18]}, {'wait': 18}] + [
                     N('Narration', "Halfway across the shell-pocked dunes, heat-haze splits open around a charging Ashkaar outrider!"),
                     N('Ashkaar Sled-Raider', "Halt those runners! Everything crossing the Dry Tide pays toll to the Ember Host!"),
                     N('Caravan-mother', "Try reading the white cross on the tarp, genius—half the boys on sled two are *yours*!"),
                     N('Ashkaar Sled-Raider', "Save the speeches, carter! Drop the crates or watch your wheels burn!"),
                     IF('setBattleRule("field", :DESERT); TrainerBattle.start(:ASHKAAR_SOLDIER_M, "Sled-Raider")',
                        [N('Ashkaar Sled-Raider', "Gah—fine! Pull back! Tell the quartermaster those carters hired a monster!"),
                         N('Caravan-mother', "Sleds through, axles intact, every patient still breathing—and that boy's gonna hear it from his own medic!"),
                         N('Caravan-mother', "Here—take the White Banner, \\PN. Fly it where the armies meet, and folks will actually stop to listen."),
                         S('pfm_set(:sq_bone_carters_banner_done)'),
                         SE('Item get')],
                        [N('Caravan-mother', "Easy—we swung the runners wide and made it back to camp in one piece."),
                         N('Caravan-mother', "Patch your team up and grab some tea. The sleds will wait for you.")])],
                    [N('Caravan-mother', "Fair enough. Check your potions first—the sand out there isn't forgiving.")]], cancel=1)])]
    return [ev('RB Bone-Carters White Banner', (10, 12),
               page([]),
               page(talk, 'NPC 20', 'down', cond=CH13))]


def main():
    SL.patch('363_cragholm_lift_galleries.yaml', 363, lift_galleries(), tag=TAG)
    SL.patch('785_darkglass_mine_b1f.yaml', 785, darkglass_b1f(), tag=TAG)
    SL.patch('930_bone_carters_camp.yaml', 930, bone_carters(), tag=TAG)
    print('story_reboot_ch13: 363, 785, 930 patched cleanly')


if __name__ == '__main__':
    main()
