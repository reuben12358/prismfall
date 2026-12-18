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
        N('Narration', "War refugees from Ossaria's dunes crowd the iron lift landings while Warden Bastian steadies a jammed hoist winch by hand."),
        P('BASTIAN', 'serious', "Easy, folks—these cables held three hundred tons of ore before the Mandate existed. They'll hold your carts."),
        P('BASTIAN', 'happy', "\\PN! Heard Orin slapped fugitive posters across Zenith. Good—means you're still irritating the right people."),
        P('BASTIAN', 'happy', "Step into Cragholm Gym when you're ready for Badge Thirteen. Afterward, we've got trouble down in Darkglass Mine."),
    ]
    ruin = [
        P('BASTIAN', 'angry', "You've got nerve walking into my lifts with Lucent's Mind Plate burning in your pack, \\PN."),
        P('BASTIAN', 'angry', "League law says a challenger gets a badge match—so I'll fight you in my arena. Don't expect hospitality after."),
    ]
    scene = [IF('$game_variables[162] == 0', [IF(RUIN, ruin, canon), SETV(1)])]
    wait_gym = [IF(RUIN,
                   [P('BASTIAN', 'angry', "Arena's that way. Get it over with.")],
                   [P('BASTIAN', 'serious', "Cragholm Gym's open, \\PN. Badge Thirteen first—then we talk about Darkglass.")])]
    bells = [IF(RUIN,
                [P('BASTIAN', 'angry', "Seismic bells are ringing under Darkglass Mine. If that's you, I swear on the seams—"),
                 P('BASTIAN', 'angry', "...Go. My miners are already running for the lifts.")],
                [P('BASTIAN', 'serious', "Hard as bedrock. And brace yourself—seismic bells just tripped beneath Darkglass Mine!"),
                 P('BASTIAN', 'serious', "Someone's drilling straight into the Stone Plate vein. Take the seam passage down to B1F—hurry!")])]
    t = strips('RB Lift landing', [(x, 11) for x in (23, 24, 25)], CH13, scene)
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
            N('Narration', "Groudon subsides into the cooling obsidian deep."),
            IF(RUIN,
               [N('Narration', "You tear the Stone Plate free of its basalt cradle and into your own pack.")],
               [N('Narration', "Bastian's miners rush down the seam to shore up the Stone Plate—safe in Cragholm's keeping.")]),
            SETV(3),
            {'var': ['STORY_CHAPTER', 14]},
        ]),
    ]
    canon = [
        N('Narration', "Ilana stands above a roaring magma fissure as Directorate drills bite into the basalt cradle of the Stone Plate."),
        IF('pf_chose?(:ch8_reids_bridge, :let_cross)', [
            N('Narration', "Reid stands stiffly by the upper refugee bulkhead, horrified as falling slag nearly strikes two miners!"),
            P('REID', 'panic', "Ilana—STOP THE DRILL! The refugee lift gallery is right above that seam!"),
            P('ILANA', 'serious', "Hold your post, Reid. One more minute and the Stone Plate is clear—"),
        ]),
        SE('Earth4'), {'wait': 12},
        S('Prismfall::StageTableau.show("pf_stage_ch13_groudon", 2.5)'),
        N('Narration', "GROUDON rises out of the magma cauldron in blinding volcanic heat!"),
        S('Prismfall::StageTableau.hide'),
        P('ILANA', 'shocked', "...That tremor isn't our drill. Stand back—\\PN!"),
        IF('setBattleRule("field", :VOLCANIC); TrainerBattle.start(:FIXER_ILANA, "Ilana", 2)', [
            P('ILANA', 'angry', "...Fine! Leave the Stone Plate—pull every unit out before the ceiling drops!"),
            MV('RB Ilana (Darkglass)', ['up', 'up', {'opacity': 0}]),
            IF('pf_chose?(:ch8_reids_bridge, :let_cross)', [
                N('Narration', "Reid stares at Ilana's retreating back, shaking with disgust."),
                P('REID', 'angry', "She didn't even check if those miners made it out... Never again."),
            ]),
        ] + groudon),
    ]
    ruin = [
        N('Narration', "You fire the mining bore into the Stone Plate cradle yourself! Ilana AND Bastian's miners rush in together to stop you!"),
        P('ILANA', 'shocked', "Stop—you're over-pressurizing the caldera shelf! Even Orin wouldn't wake what's under there!"),
        P('BASTIAN', 'angry', "Back off that drill, \\PN!"),
        IF('setBattleRule("field", :VOLCANIC); TrainerBattle.start(:FIXER_ILANA, "Ilana", 2)', [
            MV('RB Ilana (Darkglass)', ['up', 'up', {'opacity': 0}]),
            SE('Earth4'), {'wait': 12},
            S('Prismfall::StageTableau.show("pf_stage_ch13_groudon", 2.4)'),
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
               [N('Caravan-mother', "The White Banner flies over every sled we run now. Isenmar and Ashkaar both know what it means—because of you.")],
               [N('Caravan-mother', "Medical sleds, three of them, and a no-man's-land between the shield-lines. Ashkaar sled-raiders hit anything that moves."),
                N('Caravan-mother', "Ride escort to the far dune and the White Banner is yours. Captain Astrid honours it. So do the carters."),
                CH(['Escort the medical sleds.', 'Not yet.'],
                   [[SE('Door enter')] + [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}, {'tone': [0, 0, 0, 0, 18]}, {'wait': 18}] + [
                     N('Ashkaar Sled-Raider', "Turn those sleds around! Everything on this sand belongs to the Ember Host!"),
                     IF('setBattleRule("field", :DESERT); TrainerBattle.start(:ASHKAAR_SOLDIER_M, "Sled-Raider")',
                        [N('Caravan-mother', "Sleds through, every patient breathing! Here—take the White Banner. Fly it where the armies meet."),
                         S('pfm_set(:sq_bone_carters_banner_done)'),
                         SE('Item get')],
                        [N('Caravan-mother', "We turned back in time. Patch your team up—the sleds will wait.")])],
                    []], cancel=1)])]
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
