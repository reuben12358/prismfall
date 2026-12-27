"""Story reboot, Chapter 10 "The Thaw & The Split Road": story/59_REBOOT_SCRIPT_CH10.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V159 RB_CH10_STEP, Cap 63, Anja Gym 10):
  0 Whalebone Road (712): Astrid vs Hollis Border Standoff, Tessa's Split Check (RIVAL_TESSA 2
    if :ch8_reids_bridge == :cover OR (:ch1_tide_stone == :turned_in && :ch6_mirefen_strike == :convoy)),
    :ch10_standoff (:astrid / :mediate / :hollis)                                                  -> 1 (Rimeholt opens)
  1 Rimeholt Gym 10 (313, Anja): badge hook in 053_StoryReboot.rb                                   -> 2
  2 Whalebone Keep Ice Vault (308): StageTableau("pf_stage_ch10_kyogre"), Reid's unannounced
    redemption return if :cover (:rb_ch10_reid_back; :reid_returns is only on saves from before 2026-12-27), and then on every road
    :ch10_mila_split (:save_frostwick / :stop_solis /
    choice game over :GO_RB_ICE_FALL), Kyogre boss (:KYOGRE_ISENMAR)                                -> 3 (V102 = 11)

Side content:
  - Travelling Octave #4 (Vaporeon Specialist, Map 300 Rimeholt Harbour) -> banks :WATERSTONE.

    python3 -I layouts/story_reboot_ch10.py && python3 -I build.py 712 300 308 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHAKE, FLASH, BUBBLE, TURN, WALK, extra      # the stage business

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
# Two lines across the road, Isenmar's on the west with a Walrein in it and Crownhaven's on the east, and nobody between
# them but Tessa. Anja comes down from the arch to end it.
ASTRID, HOLLIS, TESSA_712, ANJA_712 = ('RB %s (Standoff)' % n for n in ('Astrid', 'Hollis', 'Tessa', 'Anja'))
SHIELDS, COLUMN = ['RB Shield %d (Standoff)' % i for i in (1, 2, 3)], ['RB Trooper %d (Standoff)' % i for i in (1, 2, 3, 4)]
WALREIN, ANJAS = 'RB Walrein (Standoff)', "RB Anja's Froslass (Standoff)"


def every(who, route, wait=True):
    return [MV(n, ['through_on', 'wait %d' % (i * 2)] + route, wait and n == who[-1]) for i, n in enumerate(who)]


def whalebone_road():
    tessa_split = [
        P('TESSA', 'shocked', "...Wait. Stop. Why am I even looking at you to answer that?!"),
        P('TESSA', 'sad', "We stood over a bruised Wingull together on the Strand Road, \\PN. I thought we were on the same side."),
        IF('pf_chose?(:ch8_reids_bridge, :cover)', [P('TESSA', 'angry', "Then you covered up Reid's theft, and you did it to my face!")],
           [P('TESSA', 'angry', "You sold out Saltmere and Mirefen the second it got ugly! I'm done covering your ass!")]),
        P('TESSA', 'sad', "I kept telling myself you had a plan. That if I just kept running beside you, you'd stop compromising."),
        P('TESSA', 'angry', "Captain Astrid—if Isenmar's outer resistance has room for one more trainer, I'm done making excuses for them!"),
        N('Tessa', "And \\PN—I'm not throwing away everything we dug out of that Ossuary. Step forward, and you go through me!"),
        IF('setBattleRule("field", :SNOWY_MOUNTAIN); setBattleRule("canLose"); TrainerBattle.start(:RIVAL_TESSA, "Tessa", 2)', [], []),
        P('TESSA', 'sad', "...That's it, then. I'm not even angry anymore, \\PN. Just tired of guessing which version of you shows up."),
        N('Tessa', "Here. The rubbings. Mila should have them. They'll listen to her before they listen to me."),
        N('Tessa', "Go ahead into Rimeholt. You walk your road—I'll hold the line for the towns you keep leaving behind."),
        S('pfm_set(:rb_tessa_split)'),
        SE('GUI storage pick up'), MV(TESSA_712, ['through_on', {'speed': 3}, 'left 5', 'turn_right']), {'wait': 10},      # she goes and stands with them
    ]
    standoff = [IF('$game_variables[159] == 0', [
    ] + WALK(36, 19, 'up', first='x') + [
        SE('Cries/WALREIN'), SHAKE(2, 6, 12), *every(COLUMN, ['left', 'turn_left'], wait=False), MV(HOLLIS, ['left', 'turn_left']), SE('Anim/metal'),
        *every(SHIELDS, ['right', 'turn_right'], wait=False), MV(ASTRID, ['turn_right']), {'waitmove': True}, {'wait': 8},
        P('HOLLIS', 'deadpan', "Three permits, Captain Astrid. Not one of them covers an armed escort."),
        P('ASTRID', 'neutral', "Check page four. I stapled Isenmar's fleet seal over your stamp."),
        P('ASTRID', 'angry', "One more boot past the whale-rib arch, Hollis, and Isenmar answers your waxed paper with steel!"),
        P('ASTRID', 'serious', "We hauled our own timber and buried our own dead through three bad thaws. Crownhaven never sent a sled!"),
        P('HOLLIS', 'neutral', "Your harbour shelf is already fracturing, Captain. Pride will not hold Lake Rime's bedrock together."),
        P('HOLLIS', 'deadpan', "Emergency Mandate Four covers the Icicle Plate. Lower your shields before your riders freeze in place."),
        SE('Anim/metal'), *every(COLUMN, [{'jump': [0, 0]}]), {'wait': 6},
        P('ASTRID', 'angry', "Funny how every Crownhaven 'inspection' guts an outer town and fattens your damn vaults!"),
        SE('Anim/metal'), *every(SHIELDS, ['right'], wait=False), SE('Cries/WALREIN'), MV(WALREIN, ['right', {'jump': [0, 0]}]),
        MV(TESSA_712, ['through_on', {'speed': 5}, 'up', 'turn_right', 'wait 3', 'turn_left', 'wait 3', 'turn_down', {'speed': 3}, 'through_off']),
        P('TESSA', 'serious', "Stop—both of you! Pulling steel under this arch won't fix a thing—listen to what we found in the Ossuary!"),
        N('Tessa', "\\PN—we carried those rubbings half the length of Velmora. Tell them right now where you stand!"),
        IF(SPLIT_COND, tessa_split),
        CH(["Stand beside Captain Astrid's outer line",
            "Walk in between the lines and call for Anja",
            "Back Hollis's Mandate inspection order"],
           [[S('pf_choose(:ch10_standoff, :astrid)'), MV('player', ['through_on', 'left 2', 'up', 'turn_right', 'through_off']), SE('Anim/metal'), *every(SHIELDS, [{'jump': [0, 0]}]),
             P('ASTRID', 'happy', "Hah! Now THERE'S a circuit kid with iron in their spine instead of Crownhaven polish!"),
             P('HOLLIS', 'deadpan', "Noted, \\PN. I will add your name to the obstruction ledger—right beneath Captain Astrid's.")],
            [S('pf_choose(:ch10_standoff, :mediate)'), MV('player', ['through_on', 'up', 'turn_left', 'wait 4', 'turn_right', 'through_off']),
             P('ASTRID', 'angry', "Stepping between cold steel empty-handed? Damn gutsy. Stupid, and damn gutsy."),
             P('HOLLIS', 'deadpan', "Unarmed obstruction on a Mandate road. My column halts for Warden Anja—not for you.")],
            [S('pf_choose(:ch10_standoff, :hollis)'), MV('player', ['through_on', 'right', 'up', 'turn_left', 'through_off']), *every(COLUMN, ['left']),
             P('HOLLIS', 'neutral', "Sensible. Finally, someone on this road understands chain of command. Stand down, Captain."),
             P('ASTRID', 'angry', "Carry Crownhaven's banner across our ribs, \\PN. Just remember who you backed when the shelf breaks.")]],
           cancel=0),
        SE('Anim/Ice5'), FLASH(200, 230, 255, 150, 14), SHAKE(5, 10, 16), {'wait': 6},              # a crack right across the road
        *[TURN(n, 'up', wait=False) for n in [ASTRID, HOLLIS, TESSA_712, 'player'] + SHIELDS + COLUMN], {'waitmove': True},
        MV(ANJA_712, ['through_on', {'opacity': 255}, {'speed': 4}, 'down 4', {'speed': 3}], wait=False), MV(ANJAS, ['through_on', 'wait 2', {'opacity': 255}, {'speed': 4}, 'down 4']),
        P('ANJA', 'angry', "Enough! Both columns drop your arms—nobody spills blood beneath Rimeholt's whale-ribs!"),
        P('ANJA', 'serious', "The road stays under League peace until dawn. \\PN, bring your boots to Lake Hall and earn Badge Ten."),
        *every(COLUMN, ['turn_right', 'right 6', {'opacity': 0}], wait=False), MV(HOLLIS, ['through_on', 'wait 8', 'turn_right', 'right 7', {'opacity': 0}], wait=False),
        *every(SHIELDS, ['turn_left', 'left 6', {'opacity': 0}], wait=False), MV(WALREIN, ['through_on', 'wait 4', 'turn_left', 'left 6', {'opacity': 0}], wait=False),
        MV(ASTRID, ['through_on', 'wait 10', 'turn_left', 'left 6', {'opacity': 0}], wait=False),
        IF('pfm?(:rb_tessa_split)', [MV(TESSA_712, ['through_on', 'face_player', 'wait 14', 'turn_left', 'left 6', {'opacity': 0}], wait=False)],
           [MV(TESSA_712, ['through_on', 'face_player', 'wait 14', 'turn_up', 'up 5', {'opacity': 0}], wait=False)]),
        MV(ANJAS, ['through_on', 'wait 12', 'turn_up', 'up 4', {'opacity': 0}], wait=False), MV(ANJA_712, ['through_on', 'wait 16', 'turn_up', 'up 5', {'opacity': 0}]), {'waitmove': True},
        SETV(1),
    ])]

    t = strips('RB Standoff trigger', [(x, 19) for x in range(33, 39)], CH10, standoff)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev('RB Astrid (Standoff)', (33, 17), page([]), page(standoff, 'ASTRID', 'right', cond=CH10), page(HIDE, cond=AT(1))),
        ev('RB Hollis (Standoff)', (38, 17), page([]), page(standoff, 'HOLLIS', 'left', cond=CH10), page(HIDE, cond=AT(1))),
        ev('RB Tessa (Standoff)', (35, 18), page([]), page(standoff, 'TESSA', 'up', cond=CH10), page(HIDE, cond=AT(1))),
    ] + t + [
        extra(n[3:], at, 'trainer_ISENMAR_SOLDIER_M', 'right', CH10, AT(1), hidden=False) for n, at in zip(SHIELDS, ((31, 16), (31, 17), (31, 18)))] + [
        extra(n[3:], at, look, 'left', CH10, AT(1), hidden=False) for n, at, look in zip(COLUMN, ((40, 15), (40, 16), (40, 17), (40, 18)), ('trainer_MERIDIAN_AGENT_M', 'trainer_MERIDIAN_AGENT_F') * 2)] + [
        extra(WALREIN[3:], (31, 15), 'Followers/WALREIN', 'right', CH10, AT(1), hidden=False, step=True),
        extra(ANJA_712[3:], (35, 11), 'ANJA', 'down', CH10, AT(1)), extra(ANJAS[3:], (36, 10), 'Followers/FROSLASS', 'down', CH10, AT(1), step=True),
    ]


# ---- 300: Rimeholt — Travelling Octave #4 (Vaporeon Specialist) ----------------------------------------------------
def rimeholt():
    talk = [IF('pfm?(:rb_octave4_done)',
               [N('Octave Singer (Tide)', "Your Water Stone is banked with our sixth voice. Sail clear of the pack ice, challenger!")],
               [N('Octave Singer (Tide)', "Cold rain sharpens the current and exposes stiff footwork. Care to test your squad against my Vaporeon?"),
                CH(['Accept the Tide test.', 'Maybe later.'],
                   [[IF('Prismfall::Reboot.wild_pair([[:VAPOREON, 62, 0]], :WATER_SURFACE)',
                        [N('Octave Singer (Tide)', "Fluid timing! You rode every swell cleanly—I've banked a Water Stone for the Octave's Eevee."),
                         S('Prismfall::Reboot.octave_bank(4, :WATERSTONE)'),
                         S('pfm_set(:rb_octave4_done)')],
                        [N('Octave Singer (Tide)', "The swell caught you off balance—warm your gloves by the hearth and try again.")])],
                    []], cancel=1)])]
    # After Anja, before the Ice Vault (Gemini's EX-15): Mila and Tessa at the brazier, if Tessa is still on your side of the road
    MIL, TES = 'RB Mila (Rimeholt brazier)', 'RB Tessa (Rimeholt brazier)'
    brew = [IF('pfm?(:rb_ch10_brew)', [P('MILA', 'neutral', "There's more in the pot. Whalebone Keep can wait till you can feel your hands.")], [
        TURN(MIL, 'right', wait=False), TURN(TES, 'left'),
        P('MILA', 'neutral', "Drink the ginger brew, Tessa. Your teeth are clicking like loose sled-bolts."),
        P('TESSA', 'deadpan', "I'm fine. I just want a map of Solis's vent shafts before dawn."),
        TURN(MIL, 'face_player'), SE('GUI storage put down'), {'wait': 6}, TURN(MIL, 'right'),
        P('MILA', 'happy', "Nobody reads maps with blue fingers. Even \\PN took a mug."),
        {'wait': 16},
        P('TESSA', 'blush', "...Fine. If you tell Roman I shivered, I'm burning your cowbells."),
        S('$player.heal_party'), S('pfm_set(:rb_ch10_brew)')])]
    by_the_fire = lambda n, at, k, d: ev(n, at, page([]), page([{'comment': 'Condition: !map_flag(:rb_tessa_split)'}] + brew, k, d, cond=AT(2)), page(HIDE, cond=AT(3)))
    return [ev('RB Octave #4 (Tide)', (29, 27), page(talk, 'trainer_OCTAVE_SINGER', 'down')),
            by_the_fire(MIL, (25, 25), 'MILA', 'right'), by_the_fire(TES, (27, 25), 'TESSA', 'left')]


# ---- 308: Whalebone Keep Ice Vault — Kyogre Awakens & Mila's Split Road (Scene 10.3) -------------------------------
def ice_vault():
    ice_fall_go = [
        SE('Earthquake'), {'wait': 16},
        P('MILA', 'panic', "\\PN—NO! Get back off the calved lip! Those anchor cables are holding the whole shelf together!"),
        SE('Earth4'), {'wait': 14},
        P('SOLIS', 'serious', "Unwise. Severing a load-bearing resonance tether on fractured shelf-ice yields only one outcome."),
        P('SOLIS', 'neutral', "A regrettable loss of field telemetry... and of a remarkably stubborn challenger."),
        S('Prismfall.game_over(:GO_RB_ICE_FALL)'),
    ]
    hard_choice = [
        CH(["Ride the sled-run to save Frostwick",
            "Stay in the Vault to stop Solis",
            "Cut Dr. Solis's drill cables right on the ice lip"],
           [[S('pf_choose(:ch10_mila_split, :save_frostwick)'),
             P('MILA', 'happy', "Thank you, \\PN—Gran and the waystation come first, every single time!"),
             P('SOLIS', 'happy', "Predictable sentiment. Enjoy the blizzard—the Icicle Plate transfers cleanly to Crownhaven."),
             P('MILA', 'serious', "Let her run—we beat back Kyogre's surge right now and ride straight down the Hoarwood!")],
            [S('pf_choose(:ch10_mila_split, :stop_solis)'),
             P('MILA', 'sad', "Gran... bolt the stove door and hang on in there! Please!"),
             P('MILA', 'angry', "If Solis escapes with that Plate, the whole coast drowns. Let's smash her drill and calm Kyogre NOW!")],
            ice_fall_go], cancel=0),
    ]
    # You covered for him, so he comes back. He doesn't decide it for you: the question is the same on every road (Gemini's ruling, REVIEW
    # 71.3; until 2026-12-27 he saved the town and the Plate and nobody was asked).
    reid_return = [
        S('pfm_set(:rb_ch10_reid_back)'),
        SE('Anim/Thunderbolt'), {'wait': 16},
        MV('RB Reid (IceVault)', [{'opacity': 255}, 'down', 'down']),
        P('REID', 'happy', "Quit staring like I'm a ghost! Told you on that bridge I owed you one, \\PN."),
        P('MILA', 'shocked', "Reid?! How did you get past Anja's ice-locks without freezing solid?!"),
        P('REID', 'serious', "Rode in behind Frostwick's sled-pack. They've got the Hoarwood pass pinned for an hour."),
        N('Reid', "One hour, not all night! I'm riding back up to buy Gran time. Make yours count!"),
        MV('RB Reid (IceVault)', ['up', 'up', 'up', {'opacity': 0}]),
        P('MILA', 'sad', "One hour before that snow-wall breaks. Still leaves one call, \\PN—Gran, or Solis."),
    ]
    kyogre_scene = [IF('$game_variables[159] == 2', [
        SE('Earthquake'), {'wait': 18},
        S('Prismfall::StageTableau.show("pf_stage_ch10_kyogre", 2.4)'),
        P('MILA', 'shocked', "The whole glacier's screaming—\\PN, look UNDER the ice! That shadow's bigger than Rimeholt's pier!"),
        P('SOLIS', 'serious', "Extraordinary... Lake Rime's shelf was never inert bedrock. The Icicle Plate pinned a tidal counter-weight!"),
        P('SOLIS', 'happy', "Extracting it has awakened the Sea Basin itself—Kyogre! Record every reading before the abyssal pressure spikes!"),
        P('MILA', 'panic', "\\PN! Look through the north gallery—Kyogre's storm-front is roaring straight down the Hoarwood toward FROSTWICK!"),
        P('MILA', 'panic', "Damn it, Gran won't leave that stove! That storm's going to bury Frostwick alive!"),
        P('MILA', 'sad', "We can't save Frostwick AND stop Solis down here... \\PN, we can't be in two places at once!"),
        S('Prismfall::StageTableau.hide'),
        IF('pf_chose?(:ch8_reids_bridge, :cover)', reid_return), *hard_choice,
        S('Prismfall::Bosses.wild_battle(:KYOGRE_ISENMAR)'),
        IF('pf_chose?(:ch10_mila_split, :save_frostwick)', [P('SOLIS', 'neutral', "Tidal pressure collapsing. No matter. The Plate is already crated, and this data set is priceless.")],
           [P('SOLIS', 'shocked', "Tidal pressure collapsing—aborting extraction rig! This data set is already priceless.")]),
        MV('RB Solis (IceVault)', ['up', 'up', {'opacity': 0}]),
        SE('Earth4'), {'wait': 14},
        P('ANJA', 'shocked', "Kyogre's parting wake just sheared Isenmar's southern shelf clean across the strait into Ossaria's dunes!"),
        P('ANJA', 'serious', "Ashkaar's border forts won't see a sea god—they'll think Isenmar just struck first!"),
        P('MILA', 'serious', "War-sleds are already massing up the Mast Glacier road! We reach Anchorhold, fly to Skyreach, and get the truth out!"),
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
