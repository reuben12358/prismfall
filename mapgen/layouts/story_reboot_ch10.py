"""Story reboot, Chapter 10 "The Thaw & The Split Road": story/59_REBOOT_SCRIPT_CH10.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V159 RB_CH10_STEP, Cap 63, Anja Gym 10):
  0 Whalebone Road (712): Astrid vs Hollis Border Standoff, Tessa's Split Check (RIVAL_TESSA 2
    if :ch8_reids_bridge == :cover OR (:ch1_tide_stone == :turned_in && :ch6_mirefen_strike == :convoy)),
    :ch10_standoff (:astrid / :mediate / :hollis)                                                  -> 1 (Rimeholt opens)
  1 Rimeholt Gym 10 (313, Anja): badge hook in 053_StoryReboot.rb                                   -> 2
  2 Whalebone Keep Ice Vault (308): StageTableau("pf_stage_ch10_kyogre"), Reid's unannounced
    redemption return if :cover (auto :reid_returns) else :ch10_mila_split (:save_frostwick / :stop_solis),
    Kyogre boss (:KYOGRE_ISENMAR)                                                                   -> 3 (V102 = 11)

Side content:
  - Travelling Octave #4 (Vaporeon Specialist, Map 300 Rimeholt Harbour) -> banks :WATERSTONE.

    python3 -I layouts/story_reboot_ch10.py && python3 -I build.py 712 300 308 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch10'
STEP = 'RB_CH10_STEP'
NAMES.update({'ASTRID': 'Captain Astrid', 'HOLLIS': 'Commander Hollis', 'TESSA': 'Tessa',
              'ANJA': 'Anja', 'SOLIS': 'Dr. Solis', 'MILA': 'Mila', 'REID': 'Reid'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH10_STEP >= n
CH10 = {'var': ['STORY_CHAPTER', 10]}
SPLIT_COND = ('pf_chose?(:ch8_reids_bridge, :cover) || '
              '(pf_chose?(:ch1_tide_stone, :turned_in) && pf_chose?(:ch6_mirefen_strike, :convoy))')


# ---- 712: Whalebone Road — Border Standoff & Tessa Split Check (Scene 10.1) ----------------------------------------
def whalebone_road():
    tessa_split = [
        P('TESSA', 'angry', "Wait—why am I even asking you?!"),
        P('TESSA', 'sad', "You covered up Reid's theft to my face—or signed every outer town over to Crownhaven whenever it got messy!"),
        P('TESSA', 'angry', "Captain Astrid—I'm standing with Isenmar's outer resistance. And \\PN, if you step forward, I'm not stepping aside!"),
        IF('setBattleRule("field", :ICY); setBattleRule("canLose"); TrainerBattle.start(:RIVAL_TESSA, "Tessa", 2)', [], []),
        P('TESSA', 'sad', "...Go ahead into Rimeholt. We're not traveling together anymore."),
        S('pfm_set(:rb_tessa_split)'),
        MV('RB Tessa (Standoff)', ['left', 'left', 'up', {'opacity': 0}]),
    ]
    standoff = [IF('$game_variables[159] == 0', [
        P('ASTRID', 'angry', "One more boot past the whale-rib arch, Hollis, and Isenmar answers with steel!"),
        P('HOLLIS', 'neutral', "The Mandate covers Lake Rime's Icicle Plate, Captain. Lower your shields."),
        P('TESSA', 'serious', "Stop—both of you! \\PN, tell them what we found in the Ossuary—tell them where you stand!"),
        IF(SPLIT_COND, tessa_split),
        CH(["Stand beside Captain Astrid's outer line",
            "Step between both lines for Anja's League arbitration",
            "Back Hollis's Mandate inspection order"],
           [[S('pf_choose(:ch10_standoff, :astrid)'),
             P('ASTRID', 'happy', "Hah! Good backbone, rookie. Hollis—read the room and fall back!")],
            [S('pf_choose(:ch10_standoff, :mediate)'),
             P('ASTRID', 'neutral', "League arbitration... fine. Warden Anja's word holds on Isenmar ice.")],
            [S('pf_choose(:ch10_standoff, :hollis)'),
             P('HOLLIS', 'neutral', "Sensible. Captain Astrid, stand your column down."),
             P('ASTRID', 'angry', "Remember this day when the thaw hits, \\PN.")]], cancel=1),
        P('ANJA', 'serious', "Enough. Both columns lower your arms—\\PN, step into Rimeholt's Lake Hall and earn Badge Ten."),
        MV('RB Hollis (Standoff)', ['down', 'down', {'opacity': 0}]),
        MV('RB Astrid (Standoff)', ['up', 'up', {'opacity': 0}]),
        SETV(1),
    ])]

    t = strips('RB Standoff trigger', [(x, 19) for x in range(33, 39)], CH10, standoff)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev('RB Astrid (Standoff)', (34, 17), page([]), page(standoff, 'ASTRID', 'down', cond=CH10), page(HIDE, cond=AT(1))),
        ev('RB Hollis (Standoff)', (37, 17), page([]), page(standoff, 'HOLLIS', 'down', cond=CH10), page(HIDE, cond=AT(1))),
        ev('RB Tessa (Standoff)', (35, 18), page([]), page(standoff, 'TESSA', 'down', cond=CH10), page(HIDE, cond=AT(1))),
    ] + t


# ---- 300: Rimeholt — Travelling Octave #4 (Vaporeon Specialist) ----------------------------------------------------
def rimeholt():
    talk = [IF('pfm?(:rb_octave4_done)',
               [N('Octave Singer (Tide)', "Your Water Stone is banked with our sixth voice. Sail safe, challenger!")],
               [N('Octave Singer (Tide)', "Cold rain sharpens the current. Test your squad against my Vaporeon?"),
                CH(['Accept the Tide test.', 'Maybe later.'],
                   [[IF('Prismfall::Reboot.wild_pair([[:VAPOREON, 62, 0]], :WATER_SURFACE)',
                        [N('Octave Singer (Tide)', "Fluid timing! I've banked a Water Stone for the Octave's gift Eevee."),
                         S('Prismfall::Reboot.octave_bank(4, :WATERSTONE)'),
                         S('pfm_set(:rb_octave4_done)')],
                        [N('Octave Singer (Tide)', "The swell caught you off balance—warm up and try again.")])],
                    []], cancel=1)])]
    return [ev('RB Octave #4 (Tide)', (29, 27), page(talk, 'OCTAVE_SINGER', 'down'))]


# ---- 308: Whalebone Keep Ice Vault — Kyogre Awakens & Mila's Split Road (Scene 10.3) -------------------------------
def ice_vault():
    reid_return = [
        S('pf_choose(:ch10_mila_split, :reid_returns)'),
        SE('Anim/Thunderbolt'), {'wait': 16},
        MV('RB Reid (IceVault)', [{'opacity': 255}, 'down', 'down']),
        P('REID', 'serious', "Don't look so surprised! Told you I owed you one, \\PN!"),
        P('MILA', 'shocked', "Reid?! Where on earth did you come from?!"),
        P('REID', 'happy', "Me and Frostwick's sled-pack are holding the Hoarwood pass! You and Mila stop Solis and calm Kyogre—GO!"),
        MV('RB Reid (IceVault)', ['up', 'up', 'up', {'opacity': 0}]),
    ]
    hard_choice = [
        CH(["Ride the sled-run to save Frostwick (Solis takes Icicle Plate)",
            "Stay in the Vault to stop Solis (Save Icicle Plate; Frostwick hit)"],
           [[S('pf_choose(:ch10_mila_split, :save_frostwick)'),
             P('MILA', 'happy', "Thank you, \\PN—Gran and the waystation come first! Hold on, we're taking Kyogre down first!")],
            [S('pf_choose(:ch10_mila_split, :stop_solis)'),
             P('MILA', 'sad', "Gran... hang on in there! Let's end Solis's drill and calm Kyogre right now!")]], cancel=0),
    ]
    kyogre_scene = [IF('$game_variables[159] == 2', [
        SE('Earthquake'), {'wait': 18},
        S('Prismfall::StageTableau.show("pf_stage_ch10_kyogre", 2.4)'),
        P('SOLIS', 'serious', "Fascinating... Lake Rime's shelf was acting as Kyogre's tidal counter-weight. Extracting the Icicle Plate wakes it!"),
        P('MILA', 'panic', "\\PN! Look at the north ridge—Kyogre's blizzard-front is pouring straight down the Hoarwood toward FROSTWICK!"),
        P('MILA', 'angry', "Gran's still in the Waystation! We can't be in two places at once!"),
        S('Prismfall::StageTableau.hide'),
        IF('pf_chose?(:ch8_reids_bridge, :cover)', reid_return, hard_choice),
        S('Prismfall::Bosses.wild_battle(:KYOGRE_ISENMAR)'),
        MV('RB Solis (IceVault)', ['up', 'up', {'opacity': 0}]),
        P('ANJA', 'serious', "The shelf just broke clean into Ossaria's dunes... Ashkaar's border forts will think Isenmar attacked!"),
        P('MILA', 'serious', "The Mast Glacier road is already mobilizing war-sleds! We have to reach Anchorhold and fly to Skyreach!"),
        SETV(3),
        {'var': ['STORY_CHAPTER', 11]},
    ])]

    t = strips('RB Kyogre trigger', [(x, 22) for x in (15, 16, 17)], AT(2), kyogre_scene)
    for e in t:
        e['pages'].append(page([], cond=AT(3), through=True))
    return [
        ev('RB Solis (IceVault)', (16, 18), page([]), page(kyogre_scene, 'SOLIS', 'down', cond=AT(2)), page(HIDE, cond=AT(3))),
        ev('RB Mila (IceVault)', (15, 20), page([]), page(kyogre_scene, 'MILA', 'up', cond=AT(2)), page(HIDE, cond=AT(3))),
        ev('RB Reid (IceVault)', (17, 17), page([]), page([], 'REID', 'down', cond=AT(2), opacity=0), page(HIDE, cond=AT(3))),
    ] + t


def main():
    SL.patch('712_the_whalebone_road.yaml', 712, whalebone_road(), tag=TAG)
    SL.patch('300_rimeholt_thanes_harbour.yaml', 300, rimeholt(), tag=TAG)
    SL.patch('308_whalebone_keep_ice_vault.yaml', 308, ice_vault(), tag=TAG)
    print('story_reboot_ch10: 712, 300, 308 patched cleanly')


if __name__ == '__main__':
    main()
