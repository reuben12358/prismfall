"""Story reboot, Chapter 16 "Drowned Sanctuary": story/65_REBOOT_SCRIPT_CH16.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V165 RB_CH16_STEP, Cap 85, Nyx Gym 16):
  0 Underveil (420), the lantern-tier arch: Canon: Maren's welcome (happy if you struck / took the third road at
    Mirefen, angry if you ran the convoy) + deadpan joint slay vs Directorate enforcers + Nyx's break-in alarm -> 1
    Ruin: the four rivals hold the steps: double RIVAL_ROMAN 5 + RIVAL_TESSA 3, then RIVAL_REID 4 + RIVAL_MILA 2
    (the first win is flagged so a blackout doesn't replay it) -> the Dread Plate                       -> 2
  1 Drowned Cathedral (429), Canon: FIXER_VEX 5 on :NEW_MOON -> Vex locked up, the Dread Plate stays safe -> 2
  2 Underveil Gym 16 (433, Nyx): badge hook in 053_StoryReboot.rb                                        -> 3
  3 Underveil Gym (433): Brann forges the Mega Ring (AS_FORGE_REMEMBERS) -> the Act IV Plates ledger:
    Prismfall::Tallies.ignition? (Canon, 8+ Plates lost) -> Earned Game Over :GO_RB_CRUCIBLE_EARLY;
    else the END OF ACT IV card, STORY_ACT 5, STORY_CHAPTER 17                                           -> 4
  Travelling Octave #7 (Umbreon Specialist, Underveil 420 [28,30]) -> a Moon Stone (banked if Octave #6's
    payout hasn't happened yet, otherwise handed over directly).

    python3 -I layouts/story_reboot_ch16.py && python3 -I build.py 420 429 433 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch16'
STEP = 'RB_CH16_STEP'
NAMES.update({'MAREN': 'Maren', 'NYX': 'Nyx', 'BRANN': 'Brann', 'VEX': 'Vex', 'REID': 'Reid', 'TESSA': 'Tessa',
              'MILA': 'Mila', 'ROMAN': 'Roman'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH16_STEP >= n
CH16 = {'var': ['STORY_CHAPTER', 16]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]


# ---- 420: Underveil — Maren's welcome & Nyx's shelter / the Ruin gauntlet (Scene 16.1) ------------------------------
def underveil():
    slay_roman = [
        N('Narration', "Nyx and Roman—leaning against opposite lantern-pillars—share one slow, deeply unbothered glance."),
        P('NYX', 'deadpan', "Triple-stamped. How terrifying. Tell me, darling—did Crownhaven forget to mention your wax seal is upside down?"),
        P('ROMAN', 'deadpan', "And signed by a clerk who transferred to Ossaria three weeks ago. Also, you're both standing on a trapdoor."),
        N('Ledger Enforcer', "W-what?! That warrant was verified by—wait, what trapdoor—?!"),
        SE('Switch'),
        P('NYX', 'smug', "The one over the brackish canal, sweetheart. Though if you prefer the stairs, they're right behind your ego."),
        P('ROMAN', 'smug', "I'll count to three. One. Two—"),
        SE('Door exit'),
        N('Junior Auditor', "RETREAT! THE STATUTE DOESN'T COVER CANALS! BACK TO THE LIFT!"),
        P('NYX', 'happy', "Honestly, Roman, we should charge admission. Shame you didn't visit Nadir sooner."),
        P('ROMAN', 'deadpan', "Don't get sentimental, Nyx. Your canal smells terrible."),
    ]
    slay_tessa = [
        N('Narration', "Nyx and Tessa—leaning against opposite lantern-pillars—share one slow, deeply unbothered glance."),
        P('NYX', 'deadpan', "Triple-stamped. How terrifying. Tell me, darling—did Crownhaven forget to mention your wax seal is upside down?"),
        P('TESSA', 'deadpan', "And Section Twelve expired Tuesday. That's a Mirefen dock-stamp, not a warrant—I photographed the real one."),
        N('Ledger Enforcer', "W-what?! Impossible—who even are you two—?!"),
        SE('Switch'),
        P('NYX', 'smug', "The Warden whose trapdoor you're standing on, sweetheart. And the girl holding the receipts."),
        P('TESSA', 'smug', "The brackish canal's twenty feet straight down, by the way. Lovely swim this time of night."),
        SE('Door exit'),
        N('Junior Auditor', "RETREAT! THE STATUTE DOESN'T COVER CANALS! BACK TO THE LIFT!"),
        P('NYX', 'happy', "Honestly, Tessa, we should charge admission. Crisp footwork with that counterfeit stamp."),
        P('TESSA', 'neutral', "Wasn't even hard. Orin's auditors never read their own footnotes."),
    ]
    canon = [
        N('Narration', "Bioluminescent lanterns shimmer over flooded stone arches where Maren waits beside Warden Nyx."),
        N('Narration', "Before anyone can trade greetings, two puffed-up Directorate ledger-enforcers swagger onto the landing!"),
        N('Ledger Enforcer', "Halt! By Emergency Mandate Section Twelve, Underveil's shadow-markets and lanterns are hereby impounded!"),
        N('Junior Auditor', "Step aside, locals! We have *triple-stamped* Directorate ink and a very strict timetable!"),
        IF('pf_chose?(:ch15_roman_deal, :clean)', slay_roman, slay_tessa),
        IF('pf_chose?(:ch6_mirefen_strike, :strike) || pf_chose?(:ch6_mirefen_strike, :third_road)',
           [P('MAREN', 'happy', "Hah! Look who dropped down the Hanging Stair! Welcome to Nadir's safe-house, \\PN."),
            N('Maren', "You stood by Mirefen when it counted—beds, hot soup, and dry boots are on the house!")],
           [P('MAREN', 'angry', "Only reason I'm letting a Crownhaven lapdog past my lanterns is Nyx vouched for you."),
            N('Maren', "Mirefen remembers who signed our lifts over to Zenith. Keep your hands where I can see 'em.")]),
        P('NYX', 'neutral', "Save the nostalgia for after midnight, darling—we have an actual pest problem at the Drowned Cathedral."),
        P('NYX', 'angry', "Vex severed ties with Orin's Directorate an hour ago. Turns out even rats can smell a sinking airship."),
        P('NYX', 'serious', "He's cracking our sunken vault for the Dread Plate to buy his own passage across the outer sea."),
        N('Nyx', "Head east to the Drowned Cathedral, \\PN. I'll lock the south arch—let's end his little tour tonight."),
        SETV(1),
    ]
    ruin = [
        IF('!pfm?(:rb_ch16_ruin_g1)', [
            N('Narration', "Lantern-light ripples across the flooded steps. Four silhouettes block the arch shoulder-to-shoulder:"),
            N('Narration', "Reid, Tessa, Mila, and Roman—with Roman stepping cleanly in front of the other three!"),
            P('ROMAN', 'serious', "Hold the line behind me, all three of you. If \\PN wants the Dread Plate, they're carving through us first."),
            P('REID', 'sad', "\\PN... please. One last time—stop before there's nothing left of who we were on that ferry!"),
            P('TESSA', 'angry', "Save your breath, Reid! Look at their eyes—they stopped listening back in Lucent!"),
            P('MILA', 'serious', "No more splitting up. Together, then—just like we should've stood from the start!"),
            IF('setBattleRule("field", :NEW_MOON); TrainerBattle.start(:RIVAL_ROMAN, "Roman", 5, :RIVAL_TESSA, "Tessa", 3)',
               [S('pfm_set(:rb_ch16_ruin_g1)'), S('$player.heal_party')]),
        ]),
        IF('pfm?(:rb_ch16_ruin_g1)', [
            P('REID', 'angry', "Roman—Tessa! Hold on—Mila and I aren't letting them past this arch!"),
            IF('setBattleRule("field", :NEW_MOON); TrainerBattle.start(:RIVAL_REID, "Reid", 4, :RIVAL_MILA, "Mila", 2)', [
                P('ROMAN', 'angry', "...Get up, Reid... get back to Crownhaven... warn Harlan and Orin..."),
                N('Narration', "Silence settles over the flooded lantern tiers as you step past all four fallen rivals."),
                N('Narration', "Inside the empty Drowned Cathedral, you lift the Dread Plate straight from its sunken cradle."),
                SETV(2),
            ]),
        ]),
    ]
    scene = [IF('$game_variables[165] == 0', [IF(RUIN, ruin, canon)])]
    t = strips('RB Lantern-tier arch', [(x, 18) for x in (20, 21, 22, 23)], CH16, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))

    octave = [IF('pfm?(:rb_octave7_done)',
                 [N('Octave Singer (Moon)', "Seven voices sung beneath the stone. Only the final Octave remains—where the Gloamwood thins.")],
                 [N('Octave Singer (Moon)', "Down here beneath the cliffs, the moon never rises—yet Umbreon's rings still keep perfect time."),
                  N('Octave Singer (Moon)', "Can your squad match our seventh chord in the dark?"),
                  CH(['Accept the Moon test.', 'Not yet.'],
                     [[IF('Prismfall::Reboot.wild_pair([[:UMBREON, 84, 0]], :NEW_MOON)',
                          [N('Octave Singer (Moon)', "A luminous, moonlit tempo! The Octave's seventh voice owes you its Moon Stone."),
                           S('PrismfallMaps.flags[:octave_eevee_awarded] ? pbReceiveItem(:MOONSTONE) : Prismfall::Reboot.octave_bank(7, :MOONSTONE)'),
                           IF('!PrismfallMaps.flags[:octave_eevee_awarded]',
                              [N('Octave Singer (Moon)', "I've banked it with the Frost singer in Gravenmoor. Finish the sixth voice and it's yours.")]),
                           S('pfm_set(:rb_octave7_done)')],
                          [N('Octave Singer (Moon)', "The shadows outlasted your cadence. Rest beneath the lanterns and try again.")])],
                      [N('Octave Singer (Moon)', "The dark is patient. Return when you wish to sing.")]], cancel=1)])]
    return [
        ev('RB Maren (Lantern tiers)', (20, 16), page([]), page(scene, 'MAREN', 'down', cond=CH16), page(HIDE, cond=AT(1))),
        ev('RB Nyx (Lantern tiers)', (22, 16), page([]), page(scene, 'NYX', 'down', cond=CH16), page(HIDE, cond=AT(1))),
        ev('RB Octave #7 (Moon)', (28, 30), page([]), page(octave, 'trainer_OCTAVE_SINGER', 'down', cond=CH16)),
    ] + t


# ---- 429: Drowned Cathedral of Aurel — Vex's rogue final stand (Scene 16.2) -----------------------------------------
def drowned_cathedral():
    scene = [IF('$game_variables[165] == 1 && !' + RUIN, [
        N('Narration', "Vex crouches atop the sunken altar beside a sputtering siphon box, wild-eyed as black water laps the steps."),
        N('Narration', "Behind you, Warden Nyx swings the iron south-arch gate shut with one gloved hand."),
        P('VEX', 'angry', "Stay back, both of you! I know how Orin's math works—there's no chair at his table for a street fixer!"),
        P('VEX', 'smug', "Once that Crucible fires, guys like me get swept under the rug. One Dread Plate buys me a boat off this continent!"),
        P('NYX', 'deadpan', "You spent four whole acts slithering through everybody else's basements, Vex. Funny how they all end in mine."),
        P('NYX', 'serious', "You ran out of tunnels—and out of buyers. Take him down, \\PN."),
        IF('setBattleRule("field", :NEW_MOON); TrainerBattle.start(:FIXER_VEX, "Vex", 5)', [
            P('VEX', 'panic', "No—no, my whole squad's out! Hey, wait—easy! Don't throw me in Nyx's lockup, I'll talk!"),
            P('NYX', 'smug', "Dry cell, cold porridge, zero windows—consider it a lovely sabbatical until the Equinox passes."),
            P('NYX', 'happy', "Maren, collect the trash. Velmora's done tripping over Vex's errands."),
        ] + BLACK + [
            MV('RB Vex (Altar)', [{'opacity': 0}]),
        ] + FADEIN + [
            N('Narration', "Vex is off the board for good. Beneath the dark water, the Dread Plate rests safely in Underveil."),
            P('NYX', 'happy', "Clean finish, \\PN. Step into Underveil Gym for Badge Sixteen—fair warning, I fight Doubles and never play nice."),
            P('NYX', 'neutral', "Oh—and Warden Brann hauled half an anvil down the Hanging Stair just to wait by my doors for you."),
            SETV(2),
        ]),
    ])]
    t = strips('RB Sunken nave', [(x, 16) for x in (15, 16, 17, 18)], AT(1), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev('RB Vex (Altar)', (17, 14), page([]), page(scene, 'VEX', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Nyx (Cathedral)', (16, 17), page([]),
           page([P('NYX', 'serious', "Vex is cornered up on the altar. I've got the south arch bolted—go end it.")],
                'NYX', 'up', cond=AT(1)),
           page(HIDE, cond=AT(2))),
    ] + t


# ---- 433: Underveil Gym — Brann's Mega Ring & the end-of-Act-IV Plates ledger ---------------------------------------
def underveil_gym():
    act4_end = [
        S('pfm_card(:PF_RB_ACT4_END, "END OF ACT IV", "The Mirror Underground & The Crucible")'),
        SETV(4),
        {'var': ['STORY_ACT', 5]},
        {'var': ['STORY_CHAPTER', 17]},
    ]
    # Ruin (Claude, 2026-12-23): until now Brann gave the player who'd just taken the Dread Plate his blessing
    ruin = [
        P('BRANN', 'angry', "I'd made you this before I heard."),
        N('Brann', "I don't un-make things. So take it. There's Cindervault iron in the rim. You can look at that when it gets quiet."),
        S('pbReceiveItem(:MEGARING) if !$bag.has?(:MEGARING)'),
        P('BRANN', 'serious', "Don't come to my forge."),
    ] + act4_end
    scene = [IF('$game_variables[165] == 3 && ' + RUIN, ruin), IF('$game_variables[165] == 3 && !' + RUIN, [
        N('Narration', "Warden Brann waits beside the Gym doors, turning a small, soot-warmed iron box in his scarred hands."),
        P('BRANN', 'happy', "Sixteen badges' worth of soot, frost, and bruised knuckles. Told you in Cindervault good steel doesn't crack—it tempers."),
        N('Narration', "He clicks the latch open. Inside rests a hand-beaten band of dark hearth-iron set with a luminous Key Stone."),
        P('BRANN', 'neutral', "Stayed up three nights over my own hearth-fire beating that band flat—couldn't let some Crownhaven jeweler touch it."),
        P('BRANN', 'happy', "Folded a sliver of Cindervault iron right into the rim, so you never forget which towns stood at your back."),
        P('BRANN', 'serious', "Hold out your wrist, \\PN. A Warden doesn't forge a Mega Ring for just any challenger. You earned every hammer-strike."),
        S('Prismfall::Trials.complete(:AS_FORGE_REMEMBERS, nil, false) rescue nil'),
        S('pbReceiveItem(:MEGARING) if !$bag.has?(:MEGARING)'),
        P('BRANN', 'serious', "Crownhaven's clock is running thin. Use that bond well—Act Five won't wait for anyone to catch their breath."),
        IF('Prismfall::Tallies.ignition?', [
            N('Narration', "Every lantern along Underveil's stone ceiling flickers dead at once."),
            SE('Anim/HyperBeam'), {'wait': 20},
            N('Narration', "Through the high cavern fissures, a blinding pillar of white-gold energy tears skyward above Crownhaven!"),
            N('Narration', "Eight stolen Plates lock into place inside Orin's Crucible ahead of schedule—igniting before you ever reach Gloaming."),
            P('BRANN', 'shocked', "...No. Too many Plates slipped through our hands. The Crucible's already firing—we ran out of time!"),
            S('Prismfall.game_over(:GO_RB_CRUCIBLE_EARLY)'),
        ], [
            N('Narration', "Far above the cliffs, Crownhaven's skyline stays dark—enough Plates held beyond Orin's reach to keep the Crucible cold."),
            P('BRANN', 'happy', "The Blind Road north to Gloaming is open, \\PN. Go finish it—every forge in Velmora's burning for you."),
        ] + act4_end),
    ])]
    return [
        ev('RB Brann (Underveil Gym)', (11, 10), page([]),
           page(scene, 'BRANN', 'down', cond=AT(3), trigger='autorun'),
           page(HIDE, cond=AT(4))),
    ]


def main():
    SL.patch('420_underveil.yaml', 420, underveil(), tag=TAG)
    SL.patch('429_drowned_cathedral.yaml', 429, drowned_cathedral(), tag=TAG)
    SL.patch('433_underveil_gym_433.yaml', 433, underveil_gym(), tag=TAG)
    print('story_reboot_ch16: 420, 429, 433 patched cleanly')


if __name__ == '__main__':
    main()
