#!/usr/bin/env python3
"""Idempotent placement layer for all 46 Boss Wave wild boss encounters (design/BOSS_WAVE.md).

Places one `RB <Boss Name>` one-time event per registered `:WAVE_C*` boss onto its chapter map
using `storylayer.upsert_in_place` so re-runs are 100% idempotent and never disturb existing
story layers, transfers, or event IDs.

Each event:
  - Uses its verified non-articulation, edge-safe walkable focal coordinate.
  - Shows a non-Through animated `Followers/<SPECIES>` charset (`Followers/KRICKETUNE_1` for Velmoran Kricketune).
  - Plays `Pokemon.play_cry(:SPECIES, form)` + a bespoke environmental lead-in.
  - Starts `Prismfall::Bosses.wild_battle(:ID)`.
  - Gates victory strictly on `$game_variables[1] == 1` (passes `tools/check_wild_gates.py`).
  - Animates the driven-off boss leaping/withdrawing, shows a bespoke aftermath line,
    sets `pfm_set(:wave_...)`, and flips Self Switch A to hide on Page 2.
"""
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(ROOT, "mapgen")
SPECS_DIR = os.path.join(MAPGEN, "specs")
sys.path.insert(0, os.path.join(MAPGEN, "layouts"))

import storylayer as SL

# (boss_id, map_id, species, form, title, lead_in, driven_off)
BOSS_WAVE_DATA = [
    ("WAVE_C01_SQUAWKABILLY", 533, "SQUAWKABILLY", 0, "RB Cliff-Crest Squawkabilly",
     "A wild Squawkabilly drops onto the chalk stone ahead, crest flared and screaming for territory!",
     "Beaten back, the Squawkabilly screeches once and bolts up through a crack in the limestone roof."),
    ("WAVE_C01_KRICKETUNE", 519, "KRICKETUNE", 1, "RB Velmoran Kricketune",
     "A brass-shelled Velmoran Kricketune scrapes its forelegs together, filling the burrow with a ringing challenge!",
     "Its cadence broken, the Velmoran Kricketune hums a low retreat and slips deeper into the roots."),
    ("WAVE_C01_FIDOUGH", 532, "FIDOUGH", 0, "RB Hearth-Root Fidough",
     "A stout, golden Fidough plants itself over a stash of wild berries and barks a sharp warning!",
     "Satisfied you mean no harm to its cache, the Fidough trots off into a narrow root tunnel."),
    ("WAVE_C01_SKWOVET", 517, "SKWOVET", 0, "RB Hoard-Lord Skwovet",
     "A bristling Skwovet scrambles down from its heap of acorns, refusing to share a single inch of the hollow!",
     "Dropping a half-eaten berry, the Skwovet chitters indignantly and darts into the hollow's dark rafters."),
    ("WAVE_C02_VOLCARONA", 524, "VOLCARONA", 0, "RB Sun-Loom Volcarona",
     "Embers drift through the silk boughs as a towering Volcarona descends, its six wings blazing like lanterns!",
     "With a shower of cooling golden scales, the Volcarona rises smoothly above the high canopy."),
    ("WAVE_C02_DACHSBUN", 516, "DACHSBUN", 0, "RB Fernhole Dachsbun",
     "The scent of warm spice cuts the damp fern air as a fierce Dachsbun bounds out to guard its den!",
     "Ears flattened in grudging respect, the Dachsbun pads back into the warm shadows of the fernhole."),
    ("WAVE_C02_GREEDENT", 515, "GREEDENT", 0, "RB Grotto-King Greedent",
     "A scarred Greedent thumps its chest atop the mossy stone, guarding the grotto like a tiny tyrant!",
     "Huffing loudly, the Greedent scoops up its stray berries and waddles out of sight behind the rocks."),
    ("WAVE_C03_FLOATZEL", 564, "FLOATZEL", 0, "RB Riptide Floatzel",
     "Spray erupts from the cavern pool as a muscular Floatzel surges onto the rock ledge, fangs bared!",
     "Its momentum spent, the Floatzel dives cleanly beneath the tide-pool and vanishes toward the sea."),
    ("WAVE_C04_EELEKTROSS", 584, "EELEKTROSS", 0, "RB Sluice-Coil Eelektross",
     "Sparks hiss down the rusted conduits! A huge Eelektross coils out of the dark sluiceway!",
     "Crackling softly, the Eelektross releases the iron grating and glides back into the flooded turbine channel."),
    ("WAVE_C05_SANDACONDA", 616, "SANDACONDA", 0, "RB Brass-Coil Sandaconda",
     "Dry sand rains from the ceiling as a massive Sandaconda uncoils right across the rootway floor!",
     "Hissing through a veil of blown grit, the Sandaconda burrows down through the sandstone seam."),
    ("WAVE_C06_COALOSSAL", 624, "COALOSSAL", 0, "RB Ossuary Coalossal",
     "Cold kiln-ash flares orange! A hulking Coalossal heaves itself upright from the ossuary stones!",
     "Its glowing coals dimming to dull ember, the Coalossal rumbles back into the deep kiln-shafts."),
    ("WAVE_C07_TOEDSCRUEL", 639, "TOEDSCRUEL", 0, "RB Sump-Stalker Toedscruel",
     "Pale tendrils snap taut across the mire! A towering Toedscruel charges through the sump mist!",
     "Shaking off a cloud of spores, the Toedscruel retreats silently into the damp mushroom hollows."),
    ("WAVE_C08_CENTISKORCH", 674, "CENTISKORCH", 0, "RB Kiln-Back Centiskorch",
     "Heat-haze ripples over the dark sand! A blazing Centiskorch rears up from the basalt trench!",
     "Its heated belly-plates cooling, the Centiskorch slithers swiftly down a glowing vent fissure."),
    ("WAVE_C09_GOGOAT", 677, "GOGOAT", 0, "RB Briar-Horn Gogoat",
     "Heavy hooves strike the flagstone! A weathered Gogoat lowers its mossy horns to bar the rootway!",
     "Giving a single approving snort, the Gogoat leaps effortlessly up the mossy terrace and out of sight."),
    ("WAVE_C10_ARBOLIVA", 697, "ARBOLIVA", 0, "RB Heartwood Arboliva",
     "Silver leaves rustle in the still cavern air as a regal Arboliva spreads its boughs across the path!",
     "Dipping its leafy crown once in quiet acknowledgment, the Arboliva withdraws among the ancient roots."),
    ("WAVE_C11_LAPRAS", 723, "LAPRAS", 0, "RB Tide-Psalm Lapras",
     "A deep, echoing chord rolls through the sea grotto as a frost-scarred Lapras glides to the rocky shelf!",
     "Answering your victory with one clear, low note, the Lapras slips beneath the icy tide."),
    ("WAVE_C12_FLORGES", 737, "FLORGES", 0, "RB Wire-Bloom Florges",
     "Luminous petals drift beside the humming relay cables! A proud Florges rises from its sheltered hollow!",
     "Gathering a swirl of glowing petals around itself, the Florges drifts gracefully into the upper brambles."),
    ("WAVE_C13_TYRANITAR", 765, "TYRANITAR", 0, "RB Geode-Crusher Tyranitar",
     "Crystal pillars tremble underfoot! A scarred Tyranitar stomps forward, claiming the geode vault!",
     "With a final rumbling growl that shakes loose dust, the Tyranitar retreats into a deeper crystal shaft."),
    ("WAVE_C14_KOMMOO", 779, "KOMMOO", 0, "RB Jawbone Kommo-o",
     "Armored scales chime like struck bronze! A fierce Kommo-o steps into the sand den, demanding a battle!",
     "Clashing its forearm scales once in respect, the Kommo-o turns and strides back into the ridge caves."),
    ("WAVE_C14_RHYPERIOR", 776, "RHYPERIOR", 0, "RB Tomb-Breaker Rhyperior",
     "Sparks leap as a massive Rhyperior slams its gauntlets together in the middle of the tomb cut!",
     "Pounding its chest once, the Rhyperior backs into the dark quarry tunnel, yielding the chamber."),
    ("WAVE_C15_DUSKNOIR", 823, "DUSKNOIR", 0, "RB Mirror-Warden Dusknoir",
     "The air turns freezing near the glass wall! A silent Dusknoir drifts straight out of the mirror shadows!",
     "Its single red eye dimming, the Dusknoir folds back into the cold reflections of the den."),
    ("WAVE_C15_CHANDELURE", 835, "CHANDELURE", 0, "RB Noonless Chandelure",
     "Pale ghost-fire surges overhead! A gleaming Chandelure swoops down from the shade grotto ceiling!",
     "Its flames shrinking to quiet violet sparks, the Chandelure floats high into the darkened rafters."),
    ("WAVE_C15_MANDIBUZZ", 843, "MANDIBUZZ", 0, "RB Wraith-Wing Mandibuzz",
     "Bone ornaments rattle in the draft as a large Mandibuzz drops from a crag to block the wraith den!",
     "Banking on a sharp updraft, the Mandibuzz wheels away through an upper cleft in the rock."),
    ("WAVE_C15_MAGNEZONE", 817, "MAGNEZONE", 0, "RB Slag-Core Magnezone",
     "Iron dust lifts off the ground! A humming Magnezone locks its crimson optic squarely onto you!",
     "Its magnetic hum subsiding, the Magnezone hovers away down an ore-lined side drift."),
    ("WAVE_C15_HIPPOWDON", 829, "HIPPOWDON", 0, "RB Cinder-Maw Hippowdon",
     "Black grit erupts from the floor as a colossal Hippowdon surges out of the slag grotto trench!",
     "Snorting a last plume of warm dust, the Hippowdon sinks calmly back beneath the slag bed."),
    ("WAVE_C15_KLINKLANG", 837, "KLINKLANG", 0, "RB Foundry-Gear Klinklang",
     "A piercing metallic whine fills the cavern! A spinning Klinklang drops into fighting posture!",
     "Slowing its gears to a steady tick, the Klinklang drifts away through a rusted ventilation chute."),
    ("WAVE_C15_KROOKODILE", 847, "KROOKODILE", 0, "RB Slag-Jaw Krookodile",
     "Claws scrape stone in the dark! A territorial Krookodile lunges out from behind the fernhole rocks!",
     "Snapping its jaws once in frustration, the Krookodile slinks back into the deep shale tunnels."),
    ("WAVE_C15_CROBAT", 804, "CROBAT", 0, "RB Barrow-Shade Crobat",
     "Four wings slice past the barrow torches without a sound! A fierce Crobat swoops down to attack!",
     "Wheeling high above the ancient cairns, the Crobat vanishes into the vaulted darkness."),
    ("WAVE_C16_KINGDRA", 822, "KINGDRA", 0, "RB Abyss-Current Kingdra",
     "The sunken currents twist violently! A proud Kingdra surges out of the drowned archway ahead!",
     "Riding a sudden deep-sea eddy, the Kingdra glides smoothly away between the sunken columns."),
    ("WAVE_C16_DHELMISE", 824, "DHELMISE", 0, "RB Spire-Anchor Dhelmise",
     "Heavy iron groans against the flooded spires! A massive Dhelmise heaves its anchor-blade toward you!",
     "Its ghostly kelp unwinding from the rubble, the Dhelmise drifts silently into the deeper abyss."),
    ("WAVE_C16_SEISMITOAD", 825, "SEISMITOAD", 0, "RB Air-Hall Seismitoad",
     "Rings shudder across the dark water as a huge Seismitoad pounds the damp stone of the air halls!",
     "With one last low thrum, the Seismitoad splashes back into the dark drainage cistern."),
    ("WAVE_C16_METAGROSS", 826, "METAGROSS", 0, "RB Gilded-Vault Metagross",
     "Four steel legs slam down in unison! An ancient Metagross wakes to defend the gilded throne vault!",
     "Lowering its gleaming brow, the Metagross steps aside and recedes into the shadowed colonnade."),
    ("WAVE_C16_DURALUDON", 828, "DURALUDON", 0, "RB Ironbloom Duraludon",
     "Glass-bleed light flashes off alloy plates! A towering Duraludon steps out of the Ironbloom scrub!",
     "Its metallic frame ringing softly in the wind, the Duraludon strides away across the ridge."),
    ("WAVE_C17_TOGEKISS", 854, "TOGEKISS", 0, "RB Gloam-Plume Togekiss",
     "Warm silver light breaks the gloom as a radiant Togekiss swoops down to test your strength!",
     "Circling overhead with a gentle chime, the Togekiss glides away through the high root arches."),
    ("WAVE_C17_GARDEVOIR", 858, "GARDEVOIR", 0, "RB Verge-Seer Gardevoir",
     "The damp air grows strangely still. A watchful Gardevoir steps forward, weighing your spirit in battle!",
     "Bowing its head slightly, the Gardevoir dissolves into a faint shimmer and leaves the fernhole clear."),
    ("WAVE_C17_HATTERENE", 866, "HATTERENE", 0, "RB Silence-Witch Hatterene",
     "A heavy hush falls over the den! A furious Hatterene turns toward your footsteps, aura crackling!",
     "Its crackling aura fading, the Hatterene retreats quietly into the innermost shadows of the den."),
    ("WAVE_C17_HYDREIGON", 844, "HYDREIGON", 0, "RB Lightless Hydreigon",
     "Six glowing eyes flare in the dark crystal vault! A ferocious Hydreigon dives straight at you!",
     "Snarling across all three heads, the Hydreigon beats back into the high crystal chasms."),
    ("WAVE_C17_OBSTAGOON", 853, "OBSTAGOON", 0, "RB Blindwater Obstagoon",
     "A scarred Obstagoon plants itself across the path, arms crossed and roaring a challenge!",
     "Grinning with grudging respect, the Obstagoon steps aside and lopes back into the dark ferns."),
    ("WAVE_C18_GARCHOMP", 864, "GARCHOMP", 0, "RB Wyrmscar Garchomp",
     "Dust whips through the rift! A razor-finned Garchomp charges forward at blistering speed!",
     "Letting out a sharp battle cry, the Garchomp rockets up the jagged rift wall and disappears."),
    ("WAVE_C18_SALAMENCE", 869, "SALAMENCE", 0, "RB Ash-Hollow Salamence",
     "A gust of hot ash rolls down the hollow as a crimson-winged Salamence lands right in your path!",
     "Spreading its wide wings against the thermal draft, the Salamence vaults away over the ridge."),
    ("WAVE_C19_NOIVERN", 884, "NOIVERN", 0, "RB Ascent-Echo Noivern",
     "A thunderous sonic pulse rings through the cavern! A sleek Noivern swoops down from the vault!",
     "Echoes fading behind it, the Noivern banks upward into the dark heights of Sovereign's Ascent."),
    ("WAVE_C19_DRAGONITE", 885, "DRAGONITE", 0, "RB Sovereign-Guard Dragonite",
     "A powerful Dragonite descends onto the stair landing, testing every challenger bound for the summit!",
     "Nodding with calm approval, the Dragonite lifts off cleanly and clears the ascent ahead."),
    ("WAVE_C19_AERODACTYL", 886, "AERODACTYL", 0, "RB Summit-Fang Aerodactyl",
     "A piercing cry cuts the mountain wind! A feral Aerodactyl dives straight onto the summit ledge!",
     "Riding the fierce ridge gale, the Aerodactyl climbs back into the high clouds above the peak."),
    ("WAVE_C19_MILOTIC", 888, "MILOTIC", 0, "RB Glassfall Milotic",
     "Prismatic ripples spread across the scarred pool as a luminous Milotic rises to challenge you!",
     "Diving smoothly in a trail of silver foam, the Milotic returns to the quiet depths of the Scar."),
    ("WAVE_C20_MAMOSWINE", 880, "MAMOSWINE", 0, "RB Pilgrim-Tusk Mamoswine",
     "The mountain stone shudders! A colossal Mamoswine lowers its frost-rimmed tusks across Pilgrim Pass!",
     "Snorting a plume of white steam, the Mamoswine lumbers off onto an upper snow-shelf."),
    ("WAVE_C20_AGGRON", 892, "AGGRON", 0, "RB Toll-Bastion Aggron",
     "Steel armor rings against the cliff! A battle-scarred Aggron steps across Dominar's Toll to bar the way!",
     "Yielding the mountain road with a deep rumble, the Aggron withdraws to its rocky overlook."),
]


def main():
    spots_path = "/tmp/boss_wave_spots.json"
    if not os.path.exists(spots_path):
        raise SystemExit(f"Missing {spots_path} (run reach focal-tile scanner first)")
    spots = json.load(open(spots_path, encoding="utf-8"))

    changed_maps = []
    for bid, mid, sp, form, title, lead_in, driven_off in BOSS_WAVE_DATA:
        info = spots[bid]
        assert info["map"] == mid, f"Map mismatch for {bid}: {info['map']} vs {mid}"
        x, y = info["at"]
        facing = info.get("dir", "down")
        sprite = f"Followers/{sp}_{form}" if form else f"Followers/{sp}"
        flag = bid.lower()

        cmds = [
            {"script": f"Pokemon.play_cry(:{sp}, {form}) rescue nil"},
            lead_in,
            {"script": f"Prismfall::Bosses.wild_battle(:{bid})"},
            {
                "if": "$game_variables[1] == 1",
                "then": [
                    {
                        "move": {
                            "who": 0,
                            "route": ["through_on", {"jump": [0, -1]}, {"opacity": 0}],
                            "wait": True,
                        }
                    },
                    driven_off,
                    {"script": f"pfm_set(:{flag})"},
                    {"selfswitch": ["A", True]},
                ],
            },
        ]

        ev = {
            "type": "event",
            "name": title,
            "at": [x, y],
            "pages": [
                {
                    "graphic": {"sprite": sprite, "dir": facing},
                    "trigger": "action",
                    "step": True,
                    "move": "fixed",
                    "commands": cmds,
                },
                {
                    "cond": {"self": "A"},
                    "trigger": "action",
                    "through": True,
                    "commands": [],
                },
            ],
        }

        matches = glob.glob(os.path.join(SPECS_DIR, f"{mid}_*.yaml"))
        if not matches:
            raise SystemExit(f"No spec found for map {mid} ({bid})")
        spec_path = matches[0]
        if SL.upsert_in_place(spec_path, mid, [ev]):
            changed_maps.append(mid)
            print(f"  Placed {bid:24s} -> map {mid:3d} ({os.path.basename(spec_path)}) at ({x},{y}) [{sprite}]")
        else:
            print(f"  Unchanged {bid:21s} -> map {mid:3d}")

    print(f"\nPlaced/updated {len(BOSS_WAVE_DATA)} bosses ({len(changed_maps)} specs modified).")


if __name__ == "__main__":
    main()
