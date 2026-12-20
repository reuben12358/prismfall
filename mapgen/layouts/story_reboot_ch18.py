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
    (Prismfall::Tallies.astrid_respect?) -> the live ceasefire; otherwise :ch18_front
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
        N('Narration', "Amber heat shimmers off the vitrified canyon walls where the indigo-gold Draco Plate hums beneath ash."),
        P('SIGRUN', 'serious', "Ancient Ashkaar lords swore their oaths on this stone, \\PN—because the White Flame burns every lie away."),
        P('SIGRUN', 'neutral', "My father Hrothgar marched down onto those dunes thinking steel alone makes a king. Let's wake an older judge."),
        SE('Anim/HyperBeam'), {'wait': 10},
        S('Prismfall::StageTableau.show("pf_stage_ch18_reshiram", 2.6)'),
        N('Narration', "Above the glowing Draco Plate, RESHIRAM unfurls snow-white wings, igniting a towering pillar of golden fire!"),
        N('Narration', "The canyon roars like a waking furnace—blinding, pure, and fierce enough to turn the ash-clouds silver."),
        P('SIGRUN', 'happy', "Truth doesn't burn to destroy—it burns to clear the smoke! Reshiram recognizes eighteen honest badges!"),
        P('SIGRUN', 'serious', "Stand your ground, Challenger! Answer the White Flame with everything you carried here!"),
        S('Prismfall::StageTableau.hide'),
        IF('Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)', [
            N('Narration', "The golden blaze settles into a warm halo. Reshiram lowers its radiant crest before you in solemn respect."),
            P('SIGRUN', 'happy', "...Not a single step back. Even my father would've dropped his lance watching that."),
            P('SIGRUN', 'serious', "Climb aboard, \\PN! Reshiram's wings can carry us straight south over Ossaria's war-front!"),
            N('Narration', "Reshiram spreads its luminous wings and rockets out of Wyrmscar into the storm-lit sky."),
            SETV(2),
        ] + BLACK + [
            S('pfm_card(:PF_RB_TESSA_FRONT_CARD, "SIDE STORY — THE GLASS DUNES FRONT", "TESSA")'),
            S('pf_interlude_start(10)'),
            {'transfer': {'map': 920, 'x': 20, 'y': 24, 'dir': 'up'}},
        ] + FADEIN),
    ]
    ruin = [
        N('Narration', "Sigrun plants herself before the White-Flame altar in iron silence, cloak whipping in the rising heat."),
        P('SIGRUN', 'angry', "Sixteen stolen Plates wasn't enough for you. Even a dragon knows when a hunter has lost their soul."),
        N('Narration', "The canyon ignites around her in blinding amber light, forcing Sigrun back from the altar stone."),
        SE('Anim/HyperBeam'), {'wait': 10},
        S('Prismfall::StageTableau.show("pf_stage_ch18_reshiram", 2.6)'),
        N('Narration', "RESHIRAM unfurls snow-white wings over the Draco Plate, its scorching white fire turned squarely on you!"),
        S('Prismfall::StageTableau.hide'),
        IF('Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)', [
            N('Narration', "Reshiram's golden flame splinters into drifting ash. You pry the final Draco Plate from the stone."),
            N('Narration', "Far below Wyrmscar's rim, smoke climbs off the burning Glass Dunes. You don't even glance down."),
            N('Narration', "All seventeen Plates hang heavy at your side. The Pilgrim Pass is open."),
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
        P('SIGRUN', 'serious', "My Salamence can carry us straight south to the Coronation Road below Crownhaven's Eighteen Gates."),
        P('SIGRUN', 'neutral', "Or we can linger here a while if you still have business on the Glass Dunes front."),
        CH(['Fly with Sigrun to the Coronation Road (Crownhaven)', 'Stay on the Rimed Sands for now'],
           [BLACK + [{'transfer': {'map': 893, 'x': 52, 'y': 50, 'dir': 'up'}}] + FADEIN,
            [P('SIGRUN', 'neutral', "I'll wait by the glass ridge whenever you're ready to fly south.")]], cancel=1),
    ]
    battle_of_dunes = [IF('$game_variables[167] == 3 && !' + RUIN, [
        N('Narration', "Reshiram's white-gold torrent meets Kyogre's receding flood-sea straight across the canyon floor!"),
        N('Narration', "A wall of silver steam roars skyward, fusing miles of soaked desert sand into gleaming bottle-green glass."),
        IF('Prismfall::Tallies.astrid_respect?(pfm?(:sq_bone_carters_banner_done))', [
            N('Narration', "On the frozen ridge, Captain Astrid plants the Bone-Carters' White Banner high against the clearing sky."),
            N('Narration', "Across the cooling glass, Warden Brann walks calmly out beside War-Commander Hrothgar's front line."),
            P('ASTRID', 'happy', "Look at the glass beneath your boots, Hrothgar! That's what our stubborn pride bought us!"),
            P('ASTRID', 'serious', "You and I aren't bleeding our people in the sleet just to keep Orin's Crucible fed!"),
            P('BRANN', 'serious', "Lower your lances, Ashkaar! Look up—even the White Flame told us to drop the iron!"),
            P('BRANN', 'happy', "Both kingdoms march on Crownhaven's Festival—NOT on each other!"),
            N('Narration', "Row by row across the bottle-green flats, Ashkaar lances dip and Isenmar shields come down."),
            P('SIGRUN', 'happy', "...My father actually lowered his banner. I didn't think I'd live to see it."),
            P('SIGRUN', 'happy', "You saved thousands of lives today, \\PN—not just by winning battles, by earning their trust!"),
            P('TESSA', 'happy', "Looks like the road to Crownhaven's open after all. Don't keep the Festival waiting, \\PN."),
        ] + DONE + fly_offer, [
            N('Narration', "Without Astrid's respect and the Bone-Carters' White Banner, neither army lowers its weapons!"),
            N('Narration', "Through the blowing steam, Ashkaar lances and Isenmar shield-columns close fast on the evacuation berms."),
            P('TESSA', 'angry', "Their flanks are pinching the medical sleds! If we bolt straight through the center, those civilians get crushed!"),
            P('SIGRUN', 'serious', "Two full marshals on either ridge, \\PN. Do we dig in and hold the sled-line, or force the center road?"),
            CH(['Hold the evacuation line with Tessa and Sigrun', 'Push straight through the center line to Crownhaven'],
               [[S('pf_choose(:ch18_front, :hold_line)'),
                 IF('!pfm?(:rb_ch18_kael_done)', [
                     P('SIGRUN', 'happy', "That's the nerve of an eighteen-badge Challenger! Take the Ashkaar flank—I'll screen the sleds!"),
                     N('Ember-Marshal Kael', "Out of the way, Crownhaven runner! Nobody halts Ashkaar's vanguard on glass or snow!"),
                     IF('setBattleRule("field", :GLASS_DUNES); TrainerBattle.start(:ASHKAAR_OFFICER, "Ember-Marshal Kael")', [
                         S('pfm_set(:rb_ch18_kael_done)'),
                         N('Ember-Marshal Kael', "...Tch. Hold the column—that kid just broke our whole spearhead!"),
                         S('$player.heal_party'),
                     ]),
                 ]),
                 IF('pfm?(:rb_ch18_kael_done)', [
                     N('Flood-Marshal Yrsa', "Ashkaar stalled—good! Clear the berm or Isenmar's shields will push right over you!"),
                     IF('setBattleRule("field", :GLASS_DUNES); TrainerBattle.start(:ISENMAR_OFFICER, "Flood-Marshal Yrsa")', [
                         N('Flood-Marshal Yrsa', "...Hold shields! Let the sleds pass! Even Isenmar knows when it's outmatched."),
                         N('Narration', "The last evacuation sled clears the ridge. Exhausted, both armies pull back across the cooling glass."),
                         P('SIGRUN', 'happy', "They're clear—every last sled. You held a war-front on grit alone, \\PN."),
                     ] + DONE + fly_offer),
                 ])],
                [S('pf_choose(:ch18_front, :push_through)'),
                 P('TESSA', 'shocked', "\\PN—NO! The evacuation berm can't hold without—"),
                 N('Narration', "Both shield-lines crash together behind you, swallowing the evacuation ridge in sleet and fire."),
                 S('Prismfall.game_over(:GO_RB_WARFRONT)')]], cancel=0),
        ]),
    ])]
    tessa = [IF('$game_variables[167] == 2 && pf_interlude?(10)', FADEIN + [
        N('Narration', "Freezing sleet whips across the Rimed Sands as evacuation sleds rattle over half-frozen dunes."),
        IF('Prismfall::Tallies.tessa_splits?',
           [P('TESSA', 'angry', "Outer resistance, lock this berm! Nobody's letting Isenmar OR Ashkaar trample civilians!"),
            P('TESSA', 'serious', "Don't wait for Crownhaven's heroes to save us—we hold our own ridge right here!")],
           [P('TESSA', 'serious', "Keep those medical sleds rolling west! Drop that supply crate and I'm making you carry it yourself!"),
            P('TESSA', 'happy', "Hold tight—\\PN and Sigrun are coming off Wyrmrest's peak any minute now!")]),
        N('Vanguard', "Clear the berm! Ashkaar's spearhead doesn't stop for stray trainers!"),
        S('setBattleRule("field", :GLASS_DUNES); setBattleRule("canLose"); TrainerBattle.start(:ASHKAAR_SOLDIER_M, "Vanguard")'),
        SE('Anim/HyperBeam'), {'wait': 12},
        N('Narration', "A blinding lance of white-gold fire parts the blizzard sky straight overhead!"),
        P('TESSA', 'shocked', "...Reshiram?! Wait—\\PN actually brought the White Flame?!"),
        P('TESSA', 'happy', "Everybody down behind the ridge—here comes the heat!"),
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
