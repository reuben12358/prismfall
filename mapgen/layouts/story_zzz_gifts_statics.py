#!/usr/bin/env python3
"""More gifts and statics for the story reboot (Reuben, 2026-12-19: "gifts and statics / need more of these!").

Ten givers (eleven Pokemon: Plusle or Minun) and twelve statics, one or two a chapter, on maps each chapter walks (Claude, 2026-12-19). The Pokemon are
registered in plugins/Prismfall Trials/143_EventMons_RebootSlate.rb (species, levels, why each is allowed when it is).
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
    pick = [N('Cheer Captain', "Big news—we're splitting the act! Plusle wants top billing on the circuit, and Minun's itching to travel."),
            N('Cheer Captain', "I can't run two tours out of one megaphoned van. Give one of 'em a real Trainer, yeah?"),
            CH(['Take Plusle.', 'Take Minun.', 'Not now.'],
               [[IF('pf_event_gift(:RB_CHEER_PLUSLE)', [N('Cheer Captain', "Plusle! Keep your pom-poms high and your Voltage higher—show Velmora what Lumen sounds like!"),
                                                         {'selfswitch': ['A', True]}])],
                [IF('pf_event_gift(:RB_CHEER_MINUN)', [N('Cheer Captain', "Minun! When the stadium goes dead quiet, you be the spark that brings the crowd back!"),
                                                        {'selfswitch': ['A', True]}])],
                [N('Cheer Captain', "No sweat! Five-six-seven-eight—we'll be right here drilling the chorus!")]], cancel=2)]
    intro = [N('Cheer Captain', "Gimme a P! Gimme an M! Gimme a Trainer whose Badge clip actually jingles!")]
    return ev('RB Cheer Captain', (50, 31), page([]), page(intro + pick, 'NPC 05', 'down', cond=ch(4)),
              page([N('Cheer Captain', "Lumen's loudest duo, now touring Velmora in two directions at once—and twice as noisy!")], 'NPC 05', 'down',
                   cond={'self': 'A'}))


SLATE = {
    # ---- Act I
    (520, '520_ferrymens_mile.yaml'): [
        gift("Ferryman's Daughter", (30, 54), 'NPC 09', 'down', 1, 'RB_FERRY_PANPOUR',
             ["This Panpour keeps sneaking onto Dad's crossing just to drench the wool-merchants' hats.",
              "A ten-minute river hop isn't nearly enough water for him. Want a co-pilot with terrible aim?"],
             "Go see the real sea, Panpour! And try not to soak any Gym Leaders before the first turn!",
             "Dad's coat has been bone-dry all week. Funny—I caught him leaving a bucket out for him anyway.",
             "Fair enough—he'll just stay here terrorizing the lunch-pails until you're ready.")],
    (541, '541_grey_saltings.yaml'): [
        static('Zangoose', (35, 55), 'ZANGOOSE', 1, 'RB_SALTINGS_ZANGOOSE',
               'A Zangoose crouches low on the white salt-crust, red claws flared, daring the marsh wind to move.')],
    (120, '120_briarwick.yaml'): [
        gift('Lullaby Singer', (37, 38), 'NPC 13', 'down', 2, 'RB_BRIARWICK_IGGLYBUFF',
             ["Hush—this tiny Igglybuff nods off to every lullaby in Briarwick except when it's allowed to hold the note.",
              "It doesn't want a cradle; it wants a stage. Would you carry its voice beyond the loom-hedges?"],
             "Hold the chorus steady for them, little balloon. Just watch the windows on the high notes.",
             "Evenings under the mulberry eaves feel strangely polite now. I miss the off-key rehearsals.",
             "No hurry. It'll keep humming against my lantern until a bolder road comes by.")],
    (552, '552_dyers_ford.yaml'): [
        static('Lickitung', (38, 30), 'LICKITUNG', 2, 'RB_FORD_LICKITUNG',
               "A Lickitung with a wildly indigo-stained tongue grins beside the dye vats. Zero remorse in those eyes.")],
    (180, '180_lumen_concourse.yaml'): [
        cheer_duo(),
        static('Espurr', (74, 20), 'ESPURR', 4, 'RB_CONCOURSE_ESPURR',
               'An Espurr sits unblinking between two brass planters, ears clamped shut against the hum of Lumen.')],
    # ---- Act II
    (200, '200_duneholt_terrace_bazaar.yaml'): [
        gift('Spice-Seller', (28, 23), 'NPC 15', 'down', 5, 'RB_BAZAAR_PANSAGE',
             ["Look at that leaf-tuft—this Pansage has eaten three weeks of my sweet basil and judged my saffron.",
              "Please, Trainer. Put it on a real circuit before my ledger turns into a salad receipt."],
             "Good riddance—and hey, don't eat the Trainer's Berries behind their back!",
             "Basil profits are up thirty percent, and somehow the stall feels half as lively.",
             "Fine, fine—I'll just lock the cardamom jar and pray until you swing back.")],
    (613, '613_sunbleach_flats.yaml'): [
        static('Drowzee', (55, 34), 'DROWZEE', 5, 'RB_FLATS_DROWZEE',
               'A Drowzee sways in the heat-haze of the flats, fingers twitching as if reeling in a daydream.')],
    (220, '220_mirefen.yaml'): [
        gift('Boatwright', (21, 16), 'NPC 10', 'down', 6, 'RB_MIREFEN_PACHIRISU',
             ["This Pachirisu rode in inside a barrel of tarred hemp and has been chewing my mooring lines into lace.",
              "Too much spark for a quiet slipway. You look like someone whose road actually needs the volts."],
             "Keep your teeth off their backpack straps, little sparkplug.",
             "Not one frayed hawser since Tuesday. Strange how loud the marsh frogs sound without that chattering.",
             "Suit yourself—I'll be over here tying double knots.")],
    (633, '633_the_gutterfall.yaml'): [
        static('Pincurchin', (30, 48), 'PINCURCHIN', 6, 'RB_GUTTERFALL_PINCURCHIN',
               'A Pincurchin grips the slick sluice-stone, purple spines popping with blue static in the mist.')],
    (240, '240_cindervault_forge.yaml'): [
        gift('Slag-Sifter', (20, 21), 'NPC 25', 'down', 7, 'RB_FORGE_ELGYEM',
             ["Pulled this Elgyem out of a cooled slag-heap—old smiths swear it dropped straight out of a clear sky.",
              "It keeps blinking coded lights at the blast-furnaces like it's phoning home. Want a strange little partner?"],
             "Try not to scramble their Pokégear compass, little star-watcher.",
             "The slag-heaps stay dark after curfew now. I still catch myself looking up for green blinks.",
             "No rush. It's busy lecturing a pile of pig-iron anyway.")],
    (641, '641_lake_sallow.yaml'): [
        static('Slakoth', (37, 27), 'SLAKOTH', 7, 'RB_SALLOW_SLAKOTH',
               "A Slakoth is sprawled face-down across the jetty planks. Moss is honestly considering moving in.")],
    (260, '260_ironreach.yaml'): [
        gift('Lamp Lineman', (14, 27), 'NPC 19', 'down', 8, 'RB_IRONREACH_DEDENNE',
             ["This round little bandit drains three streetlamps every suppertime and burps blue sparks on my boots.",
              "Take it up the mountain before the Pit Foremen dock my pay again—I'm begging you."],
             "Aha! Let there be light—and let it be somebody else's battery bill!",
             "Every iron lantern on the terrace held a charge all night. You're my favourite Champion already.",
             "All right, all right—I'll keep carrying spare fuses until you come back.")],
    (635, '635_ironway_ore_bridge.yaml'): [
        static('Inkay', (20, 15), 'INKAY', 8, 'RB_OREBRIDGE_INKAY',
               'An Inkay hangs beneath the iron truss, strobing pale gold patterns that make the gorge spin.')],
    # ---- Act III
    (280, '280_verdance.yaml'): [
        gift('Brazier Keeper', (53, 45), 'NPC 26', 'down', 9, 'RB_VERDANCE_DARUMAKA',
             ["This Darumaka is worth four coal-shovels on a frost night—and it's also toasted six striped awnings.",
              "Too much hearth-fire for one canopy market. Take it north where the snow actually needs melting."],
             "Keep the ember-bouncing for the battlefields, hothead—leave the silk tents alone!",
             "Every awning in Verdance is intact today. My hands are freezing, though.",
             "Fair enough—I'll just keep a bucket of rain-water between it and the linen stall.")],
    (680, '680_the_rootdeep.yaml'): [
        static('Munna', (36, 64), 'MUNNA', 9, 'RB_ROOTDEEP_MUNNA',
               'A Munna drifts over the sunken roots, spilling rose-coloured mist across the mossy flagstones.')],
    (712, '712_the_whalebone_road.yaml'): [
        static('Arctovish', (35, 54), 'ARCTOVISH', 10, 'RB_WHALEBONE_ARCTOVISH',
               'A sheet of glacier-ice cracks wide open—an Arctovish snaps free with a prehistoric shiver!')],
    # ---- Act IV
    (363, '363_cragholm_lift_galleries.yaml'): [
        gift('Gallery Scholar', (28, 30), 'NPC 22', 'down', 13, 'RB_CRAGHOLM_KADABRA',
             ["My Kadabra has memorized every geological ledger in Cragholm—and started correcting my footnotes in spoons.",
              "It's tired of old ink. It wants to bend a fight that hasn't been written yet. Will you take it?"],
             "Go find a theorem these dusty lifts can't hold, old friend.",
             "I've begun a third pass through the fault-records alone. My margins have never been less criticized.",
             "Take your time. It's currently levitating my inkwell out of spite.")],
    (785, '785_darkglass_mine_b1f.yaml'): [
        static('Dondozo', (24, 38), 'DONDOZO', 13, 'RB_DARKGLASS_DONDOZO',
               'The flooded gallery ripples like a harbour—an enormous Dondozo surfaces and opens one colossal eye.')],
    (380, '380_gravenmoor.yaml'): [
        gift('Foxfire Lamplighter', (38, 33), 'NPC 07', 'down', 14, 'RB_GRAVENMOOR_VULPIX',
             ["Gravenmoor's street-glass burns cold blue for the vigils. This Vulpix insists on lighting them amber-warm.",
              "The mourners aren't ready for hearth-fire yet. Carry its warmth somewhere living, would you?"],
             "Stay close to their heels when the wind turns sharp, little ember.",
             "The streetlamps burn pale blue again tonight. Still, I swear the cobbles feel a touch warmer.",
             "I'll keep its wick sheltered under my cloak until you're ready.")],
    # ---- Act V
    (841, '841_the_gloamwood_verge.yaml'): [
        static('Ursaluna', (36, 47), 'URSALUNA', 17, 'RB_GLOAMWOOD_URSALUNA',
               'An Ursaluna looms at the peat stair, clay-armoured shoulders rising as its moon-scarred brow locks onto you.')],
    (920, '920_rimed_sands.yaml'): [
        static('Kingambit', (28, 20), 'KINGAMBIT', 18, 'RB_RIMED_KINGAMBIT',
               'A Kingambit sits enthroned across the wind-scoured mine road, blade-arms folded, waiting for a worthy general.')],
}


def main():
    for (mid, spec), events in SLATE.items():
        SL.patch(spec, mid, events, tag=TAG)
    n = sum(len(e) for e in SLATE.values())
    print('story_zzz_gifts_statics: %d events on %d maps' % (n, len(SLATE)))


if __name__ == '__main__':
    main()
