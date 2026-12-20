"""Story reboot, Chapter 18 "Fire Meets Flood": story/67_REBOOT_SCRIPT_CH18.md on the maps (+ the Ruin divergence,
story/70_REBOOT_SCRIPT_RUIN_FINALE.md "Chapters 17-18").

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V167 RB_CH18_STEP, Cap 90 -> 95, Sigrun Gym 18):
  0 Wyrmrest Gym 18 (474, Sigrun): badge hook in 053_StoryReboot.rb                                       -> 1
  1 Wyrmscar Depths (865), the White-Flame altar: StageTableau "pf_stage_ch18_reshiram" -> Reshiram boss
    (:RESHIRAM_WYRMREST).
    Canon: Tessa's front card -> Interlude 10 (Tessa, Loadout 10) -> the Rimed Sands (920)                -> 2
    Ruin: Sigrun bars the altar in grim silence; Reshiram by force, the Draco Plate, straight on to the
    Pilgrim Pass                                                                     -> 4 (STORY_CHAPTER 19)
  2 Rimed Sands (920, Tessa POV, autorun): loyal / split line (Prismfall::Tallies.tessa_splits?) -> the
    Vanguard patrol (canLose) -> "Reshiram?!" -> interlude ends                                           -> 3
  3 Rimed Sands (920, the Battle of the Glass Dunes): Astrid's respect + the Bone-Carters' White Banner
    (Prismfall::Tallies.astrid_respect?) -> the live ceasefire; otherwise WARNING + :ch18_front
    (:hold_line -> Ember-Marshal Kael, then Flood-Marshal Yrsa / :push_through -> Earned Game Over
    :GO_RB_WARFRONT)                                                                 -> 4 (STORY_CHAPTER 19)

    python3 -I layouts/story_reboot_ch18.py && python3 -I build.py 865 920 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch18'
STEP = 'RB_CH18_STEP'
NAMES.update({'SIGRUN': 'Sigrun', 'TESSA': 'Tessa', 'ASTRID': 'Captain Astrid', 'BRANN': 'Brann'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH18_STEP >= n
INTER10 = {'var': ['INTERLUDE_ACTIVE', 10]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]
DONE = [SETV(4), {'var': ['STORY_CHAPTER', 19]}]


# ---- 865: Wyrmscar Depths — Reshiram awakens over the Draco Plate (Scene 18.1) --------------------------------------
def wyrmscar():
    canon = [
        S('Prismfall::StageTableau.show("pf_stage_ch18_reshiram", 2.6)'),
        N('Narration', "Above the glowing indigo-gold Draco Plate, RESHIRAM unfurls snow-white wings, igniting a towering pillar of golden fire!"),
        P('SIGRUN', 'happy', "Truth doesn't burn to destroy—it burns to clear the smoke! Reshiram recognizes eighteen honest badges!"),
        S('Prismfall::StageTableau.hide'),
        IF('Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)', [
            N('Narration', "Reshiram bows its radiant crest, letting you and Sigrun climb aboard for the flight south to Ossaria's war-front."),
            SETV(2),
        ] + BLACK + [
            S('pfm_card(:PF_RB_TESSA_FRONT_CARD, "SIDE STORY — THE GLASS DUNES FRONT", "TESSA")'),
            S('pf_interlude_start(10)'),
            {'transfer': {'map': 920, 'x': 20, 'y': 24, 'dir': 'up'}},
        ] + FADEIN),
    ]
    ruin = [
        N('Narration', "Sigrun plants herself before the White-Flame altar in grim silence."),
        N('Narration', "The canyon ignites around her, and she is forced back from the altar."),
        S('Prismfall::StageTableau.show("pf_stage_ch18_reshiram", 2.6)'),
        N('Narration', "RESHIRAM unfurls snow-white wings over the Draco Plate, its golden fire turned on you!"),
        S('Prismfall::StageTableau.hide'),
        IF('Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)', [
            N('Narration', "You claim the final Draco Plate and turn your back on the burning Glass Dunes below."),
            N('Narration', "All seventeen Plates. The Pilgrim Pass is open."),
        ] + DONE),
    ]
    scene = [IF('$game_variables[167] == 1', [IF(RUIN, ruin, canon)])]
    t = strips('RB White-Flame altar', [(x, 14) for x in (15, 16, 17, 18, 19, 20)], AT(1), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev('RB Sigrun (White-Flame altar)', (16, 11), page([]), page(scene, 'SIGRUN', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
    ] + t


# ---- 920: Rimed Sands — Tessa's POV & the Battle of the Glass Dunes (Scenes 18.2-18.3) ------------------------------
def rimed_sands():
    fly_offer = [
        P('SIGRUN', 'serious', "My Salamence can carry us straight south to the Coronation Road below Crownhaven's Eighteen Gates—or we can stay here a while if you have business on the front."),
        CH(['Fly with Sigrun to the Coronation Road (Crownhaven)', 'Stay on the Rimed Sands for now'],
           [BLACK + [{'transfer': {'map': 893, 'x': 52, 'y': 50, 'dir': 'up'}}] + FADEIN,
            [P('SIGRUN', 'neutral', "I'll wait by the glass ridge whenever you're ready to fly south.")]], cancel=1),
    ]
    battle_of_dunes = [IF('$game_variables[167] == 3 && !' + RUIN, [
        N('Narration', "Reshiram's white-gold torrent meets Kyogre's receding flood-sea across the canyon floor, fusing miles of soaked sand into gleaming bottle-green glass!"),
        IF('Prismfall::Tallies.astrid_respect?(pfm?(:sq_bone_carters_banner_done))', [
            N('Narration', "Captain Astrid raises the Bone-Carters' White Banner on the frozen ridge while Warden Brann steps beside War-Commander Hrothgar across the glass."),
            P('ASTRID', 'happy', "Look at the glass beneath your boots, Hrothgar! You and I aren't bleeding our people for Orin's Crucible!"),
            P('BRANN', 'serious', "Lower your lances, Ashkaar! Both kingdoms march on Crownhaven's Festival—NOT on each other!"),
            P('SIGRUN', 'happy', "...They actually stopped. You saved thousands of lives today, \\PN—not just by winning battles, by earning their trust!"),
        ] + DONE + fly_offer, [
            N('Narration', "Without Astrid's respect and the Bone-Carters' White Banner, neither line lowers its weapons!"),
            CH(['Hold the evacuation line with Tessa and Sigrun', 'Push straight through the center line to Crownhaven'],
               [[S('pf_choose(:ch18_front, :hold_line)'),
                 IF('!pfm?(:rb_ch18_kael_done)', [
                     IF('setBattleRule("field", :GLASS_DUNES); TrainerBattle.start(:ASHKAAR_OFFICER, "Ember-Marshal Kael")',
                        [S('pfm_set(:rb_ch18_kael_done)'), S('$player.heal_party')]),
                 ]),
                 IF('pfm?(:rb_ch18_kael_done)', [
                     IF('setBattleRule("field", :GLASS_DUNES); TrainerBattle.start(:ISENMAR_OFFICER, "Flood-Marshal Yrsa")', [
                         N('Narration', "The evacuation sleds clear the ridge. Both armies fall back across the glass."),
                     ] + DONE + fly_offer),
                 ])],
                [S('pf_choose(:ch18_front, :push_through)'),
                 S('Prismfall.game_over(:GO_RB_WARFRONT)')]], cancel=0),
        ]),
    ])]
    tessa = [IF('$game_variables[167] == 2 && pf_interlude?(10)', FADEIN + [
        IF('Prismfall::Tallies.tessa_splits?',
           [P('TESSA', 'angry', "Outer resistance, hold this berm! Nobody's letting Isenmar OR Ashkaar trample civilians!")],
           [P('TESSA', 'serious', "Keep those medical sleds rolling west! \\PN and Sigrun are coming in from Wyrmrest any minute!")]),
        S('setBattleRule("field", :GLASS_DUNES); setBattleRule("canLose"); TrainerBattle.start(:ASHKAAR_SOLDIER_M, "Vanguard")'),
        SE('Anim/HyperBeam'), {'wait': 12},
        N('Narration', "White-gold fire parts the blizzard sky overhead!"),
        P('TESSA', 'shocked', "...Reshiram?! \\PN actually brought the White Flame!"),
    ] + BLACK + [
        S('pf_interlude_end'),
        S('$player.heal_party'),
        SETV(3),
    ] + FADEIN + battle_of_dunes)]
    t = strips('RB Glass Dunes front', [(x, 22) for x in (18, 19, 20, 21, 22)], AT(3), battle_of_dunes)
    for e in t:
        e['pages'].append(page([], cond=AT(4), through=True))
    return [
        ev('RB Tessa POV (Rimed Sands)', (20, 20), page([]),
           page(tessa, cond=INTER10, trigger='autorun'),
           page(HIDE, cond=AT(3))),
        ev('RB Sigrun (Flight)', (21, 21), page([]),
           page(fly_offer, 'SIGRUN', 'down', cond=AT(4))),
    ] + t


def main():
    SL.patch('865_wyrmscar_depths.yaml', 865, wyrmscar(), tag=TAG)
    SL.patch('920_rimed_sands.yaml', 920, rimed_sands(), tag=TAG)
    print('story_reboot_ch18: 865, 920 patched cleanly')


if __name__ == '__main__':
    main()
