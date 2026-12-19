#!/usr/bin/env python3
"""More gifts and statics for the story reboot (Reuben, 2026-12-19: "gifts and statics / need more of these!").

Ten givers (eleven Pokemon: Plusle or Minun) and twelve statics, one or two a chapter, on maps each chapter walks (Claude, 2026-12-19). The Pokemon are
registered in plugins/Prismfall Trials/142_EventMons_RebootSlate.rb (species, levels, why each is allowed when it is).
Every event is named "RB ..." (reboot saves only) and shows from its chapter on (V102 STORY_CHAPTER >= n); a gift's
giver stays with a closing line, a static is gone once caught or knocked out.

Cells were picked off every path's choke point (reachable on a reboot save, not next to another event or a door, and
taking the cell away splits no walkable area). Lines are Claude's, for Gemini to voice; sprites likewise.

    python3 -I layouts/story_zzz_gifts_statics.py && python3 -I build.py 120 180 200 220 240 260 280 363 380 520 541 552 613 633 635 641 680 712 785 841 920 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import N, S, IF, CH, SE, page, ev

TAG = 'gifts_statics'


def ch(n): return {'var': ['STORY_CHAPTER', n]}


def gift(name, at, sprite, d, chapter, mon, intro, taken, after, decline="Oh—all right. I'll be here if you change your mind."):
    take = [IF('pf_event_gift(:%s)' % mon, [N(name, taken), {'selfswitch': ['A', True]}])]
    talk = [N(name, line) for line in intro] + [CH(['Take it.', 'Not now.'], [take, [N(name, decline)]], cancel=1)]
    return ev('RB ' + name, at, page([]), page(talk, sprite, d, cond=ch(chapter)),
              page([N(name, after)], sprite, d, cond={'self': 'A'}))


def static(name, at, species, chapter, mon, look, d='down'):
    fight = [SE('Cries/%s' % species), look,
             CH(['Approach it.', 'Leave it be.'],
                [[IF('[:won, :caught].include?(pf_event_battle(:%s))' % mon, [{'selfswitch': ['A', True]}])], []], cancel=1)]
    return ev('RB ' + name, at, page([]), page(fight, 'Followers/' + species, d, cond=ch(chapter), step=True),
              page([], cond={'self': 'A'}))


def cheer_duo():
    pick = [N('Cheer Captain', "We're splitting up the act! Plusle's going pro, Minun wants to see the world. One of them could go with you!"),
            CH(['Take Plusle.', 'Take Minun.', 'Not now.'],
               [[IF('pf_event_gift(:RB_CHEER_PLUSLE)', [N('Cheer Captain', 'Plusle, give them everything you\'ve got! Plus-power!'),
                                                         {'selfswitch': ['A', True]}])],
                [IF('pf_event_gift(:RB_CHEER_MINUN)', [N('Cheer Captain', 'Minun, keep them going when the crowd goes quiet!'),
                                                        {'selfswitch': ['A', True]}])],
                [N('Cheer Captain', "No rush! We rehearse here every day.")]], cancel=2)]
    intro = [N('Cheer Captain', 'Gimme a P! Gimme an M! Gimme a Trainer with a Badge clip!')]
    return ev('RB Cheer Captain', (50, 31), page([]), page(intro + pick, 'NPC 05', 'down', cond=ch(4)),
              page([N('Cheer Captain', "Lumen's loudest duo, now touring Velmora in two directions at once!")], 'NPC 05', 'down',
                   cond={'self': 'A'}))


SLATE = {
    # ---- Act I
    (520, '520_ferrymens_mile.yaml'): [
        gift("Ferryman's Daughter", (30, 54), 'NPC 09', 'down', 1, 'RB_FERRY_PANPOUR',
             ["This Panpour keeps hopping on Dad's ferry to splash the passengers.",
              "He needs someone who travels further than the far bank. Want him?"],
             "Be good, Panpour! And don't splash the Gym Leaders!",
             "Dad says the ferry's been dry since Panpour left. He misses the splashing, I think.")],
    (541, '541_grey_saltings.yaml'): [
        static('Zangoose', (35, 55), 'ZANGOOSE', 1, 'RB_SALTINGS_ZANGOOSE',
               'A Zangoose crouches on the salt crust, claws raised, sniffing for Seviper.')],
    (120, '120_briarwick.yaml'): [
        gift('Lullaby Singer', (37, 38), 'NPC 13', 'down', 2, 'RB_BRIARWICK_IGGLYBUFF',
             ["Shh... this little Igglybuff falls asleep to every song but mine.",
              "It wants to sing, not listen. Would you take it somewhere with an audience?"],
             "Sing loud for them, little one. Not too loud.",
             "Briarwick's very quiet in the evenings now. Too quiet.")],
    (552, '552_dyers_ford.yaml'): [
        static('Lickitung', (38, 30), 'LICKITUNG', 2, 'RB_FORD_LICKITUNG',
               "A Lickitung with a bright blue tongue has been at the dye vats. It doesn't look sorry.")],
    (180, '180_lumen_concourse.yaml'): [
        cheer_duo(),
        static('Espurr', (74, 20), 'ESPURR', 4, 'RB_CONCOURSE_ESPURR',
               'An Espurr stares at you from between the planters. Its ears are folded very tightly.')],
    # ---- Act II
    (200, '200_duneholt_terrace_bazaar.yaml'): [
        gift('Spice-Seller', (28, 23), 'NPC 15', 'down', 5, 'RB_BAZAAR_PANSAGE',
             ["This Pansage eats the basil off my stall faster than I can sell it.",
              "Take it on the road before it bankrupts me. Please."],
             "Off you go! And keep your hands off other people's herbs!",
             "Basil sales are up thirty percent. I hope it's eating well, wherever it is.")],
    (613, '613_sunbleach_flats.yaml'): [
        static('Drowzee', (55, 34), 'DROWZEE', 5, 'RB_FLATS_DROWZEE',
               'A Drowzee dozes in the temple court, snout twitching as if it smells a good dream nearby.')],
    (220, '220_mirefen.yaml'): [
        gift('Boatwright', (21, 16), 'NPC 10', 'down', 6, 'RB_MIREFEN_PACHIRISU',
             ["A Pachirisu stowed away in a crate of caulking. It's been chewing my ropes ever since.",
              "It needs a job. You look like you've got one."],
             "Mind your ropes. That's all I'll say.",
             "Not a single chewed rope this week. It's strange, but I'll take it.")],
    (633, '633_the_gutterfall.yaml'): [
        static('Pincurchin', (30, 48), 'PINCURCHIN', 6, 'RB_GUTTERFALL_PINCURCHIN',
               'A Pincurchin clings to the wet rock, its spines crackling in the spray.')],
    (240, '240_cindervault_forge.yaml'): [
        gift('Slag-Sifter', (20, 21), 'NPC 25', 'down', 7, 'RB_FORGE_ELGYEM',
             ["Found this Elgyem in the slag heap. Fell out of the sky, the smiths say.",
              "It keeps flashing its fingers at the furnaces. I think it wants to go somewhere else. Will you take it?"],
             "Safe travels, little star-thing.",
             "No more lights over the slag heap at night. I almost miss them.")],
    (641, '641_lake_sallow.yaml'): [
        static('Slakoth', (37, 27), 'SLAKOTH', 7, 'RB_SALLOW_SLAKOTH',
               "A Slakoth is asleep on the jetty. It doesn't look like it's moved in days.")],
    (260, '260_ironreach.yaml'): [
        gift('Lamp Lineman', (14, 27), 'NPC 19', 'down', 8, 'RB_IRONREACH_DEDENNE',
             ["This Dedenne keeps draining the street lamps. Half of Ironreach goes dark at supper.",
              "Take it before the council takes my job."],
             "There. Let there be light.",
             "Every lamp's burning on Ironreach. Thank you, Trainer.")],
    (635, '635_ironway_ore_bridge.yaml'): [
        static('Inkay', (20, 15), 'INKAY', 8, 'RB_OREBRIDGE_INKAY',
               'An Inkay clings to the planks, its lights pulsing. Looking at it too long makes your head swim.')],
    # ---- Act III
    (280, '280_verdance.yaml'): [
        gift('Brazier Keeper', (53, 45), 'NPC 26', 'down', 9, 'RB_VERDANCE_DARUMAKA',
             ["This Darumaka keeps the market's braziers lit. It also keeps setting the awnings alight.",
              "It's too much fire for one market. Take it where fire's useful."],
             "Don't let it near anyone's awning!",
             "The awnings are still in one piece. The braziers, sadly, are not as warm.")],
    (680, '680_the_rootdeep.yaml'): [
        static('Munna', (36, 64), 'MUNNA', 9, 'RB_ROOTDEEP_MUNNA',
               'A Munna floats over the old flagstones, trailing pink mist.')],
    (712, '712_the_whalebone_road.yaml'): [
        static('Arctovish', (35, 54), 'ARCTOVISH', 10, 'RB_WHALEBONE_ARCTOVISH',
               'Something is thawing out of the road-ice. An Arctovish shakes its head free and snaps at the air!')],
    # ---- Act IV
    (363, '363_cragholm_lift_galleries.yaml'): [
        gift('Gallery Scholar', (28, 30), 'NPC 22', 'down', 13, 'RB_CRAGHOLM_KADABRA',
             ["My Kadabra has read every book in the Lift Galleries twice. It's bored with me.",
              "It wants to see what isn't written down yet. Would you show it?"],
             "Go and learn something I can't teach you.",
             "I've started a third read of the galleries. Alone, this time.")],
    (785, '785_darkglass_mine_b1f.yaml'): [
        static('Dondozo', (24, 38), 'DONDOZO', 13, 'RB_DARKGLASS_DONDOZO',
               'Something enormous fills the flooded chamber. A Dondozo opens one eye—and its jaw.')],
    (380, '380_gravenmoor.yaml'): [
        gift('Foxfire Lamplighter', (38, 33), 'NPC 07', 'down', 14, 'RB_GRAVENMOOR_VULPIX',
             ["Gravenmoor's lamps used to burn blue. This Vulpix lights them warm, the old way.",
              "The town's not ready for warm. Will you take it somewhere it's wanted?"],
             "Keep it close on cold nights.",
             "The lamps are blue again. The mourners prefer it, they say.")],
    # ---- Act V
    (841, '841_the_gloamwood_verge.yaml'): [
        static('Ursaluna', (36, 47), 'URSALUNA', 17, 'RB_GLOAMWOOD_URSALUNA',
               'An Ursaluna sits at the foot of the stair, sniffing the peat. It turns its scarred head toward you.')],
    (920, '920_rimed_sands.yaml'): [
        static('Kingambit', (28, 20), 'KINGAMBIT', 18, 'RB_RIMED_KINGAMBIT',
               'A Kingambit stands across the mine road, blade-arms folded. It has been waiting for a challenger.')],
}


def main():
    for (mid, spec), events in SLATE.items():
        SL.patch(spec, mid, events, tag=TAG)
    n = sum(len(e) for e in SLATE.values())
    print('story_zzz_gifts_statics: %d events on %d maps' % (n, len(SLATE)))


if __name__ == '__main__':
    main()
