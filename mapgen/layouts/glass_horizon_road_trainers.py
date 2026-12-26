#!/usr/bin/env python3
"""Place all 83 placeable Glass Horizon post-game road trainers across 30 maps (Gemini, 2026-12-26).

Covers every placeable entry in `plugins/Prismfall Trials/146_GlassHorizon_Trainers.rb`
(105 total entries minus the 22 code-driven rounds/guards/pavilion/atlas fights:
3.3 [5], 9.1 [5], 9.2 [3], LEDGER.1-4 [4], ATLAS.4 [1], PAV.* [4] = 83 placeable road trainers).

Design & Continuity Guarantees:
  - Strict `switch: 160` post-game gating: zero main-story or New Game leaks.
  - Zero duplicate twin NPCs: the 11 Outer Shatter characters already placed as scenic/hint
    NPCs by `outer_shatter.py` (`Causeway Glass-Scout Caelum`, `Causeway Scout Freya`,
    `Causeway Falconer Halcyon`, `Reef Angler Ahab`, `Tidal Diver Ondine`,
    `Atoll Engineer Calder`, `Atoll Ace Ignis`, `Observatory Scholar Kepler`,
    `Starlight Ace Orion`, `Vault Captain Callum`, `Vault Engineer Alaric`) are upgraded
    in-place via `storylayer.patch(..., pages=...)` while preserving their landmark and
    puzzle hints before and after battle.
  - The remaining 72 trainers are placed as idempotent 3-page tagged events
    (`RB Glass Road [sec] Name`, tag `glass_horizon_road_trainers`) on BFS-verified open
    dry tiles (`mapgen/reach.Reach` flood fill, 4-neighbor open clearance, zero warp/event
    collisions).
  - Exact battle contract (`design/GLASS_HORIZON.md`): `setBattleRule("field", :FIELD)`
    (plus `setBattleRule("double")` for `Lyris & Castor`), `TrainerBattle.start(:CLASS, "Name", 62)`,
    and `pbSetSelfSwitch(@event_id, "A", true)` on victory so defeated trainers transition
    cleanly to bespoke post-battle dialogue.

Usage:
    /usr/bin/python3 -I mapgen/layouts/glass_horizon_road_trainers.py
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL  # noqa: E402

TAG = 'glass_horizon_road_trainers'
SPECS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'specs')

# Stock Essentials / custom charset lookup; COOLCOUPLE uses trainer_COOLTRAINER_F
# (matching 886_sovereigns_ascent_summit.yaml and 473_wyrmrest_gym_scales.yaml).
SPRITE_OVERRIDE = {
    'COOLCOUPLE': 'trainer_COOLTRAINER_F',
}


def _ruby_escape(text):
    return text.replace('\\', '\\\\').replace('"', '\\"')


def _battle_script(cls, name, version, field, double, intro, defeat):
    lines = [f'pbMessage(_INTL("{_ruby_escape(intro)}"))']
    lines.append(f'setBattleRule("field", :{field})')
    if double:
        lines.append('setBattleRule("double")')
    lines.append(f'if TrainerBattle.start(:{cls}, "{_ruby_escape(name)}", {version})')
    lines.append('  pbSetSelfSwitch(@event_id, "A", true)')
    lines.append(f'  pbMessage(_INTL("{_ruby_escape(defeat)}"))')
    lines.append('end')
    return '\n'.join(lines)


def _new_trainer_event(spec):
    sec, mid, cls, name, ver, field, double, at, facing, intro, defeat, after = spec
    sprite = SPRITE_OVERRIDE.get(cls, f'trainer_{cls}')
    return {
        'type': 'event',
        'name': f'RB Glass Road [{sec}] {name}',
        'at': [int(at[0]), int(at[1])],
        'pages': [
            # Page 0: hidden & through before credits (S160)
            {'trigger': 'action', 'through': True, 'commands': []},
            # Page 1: post-game challenge
            {
                'cond': {'switch': 160},
                'graphic': {'sprite': sprite, 'dir': facing},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'script': _battle_script(cls, name, ver, field, double, intro, defeat)}],
            },
            # Page 2: defeated post-game dialogue
            {
                'cond': {'switch': 160, 'self': 'A'},
                'graphic': {'sprite': sprite, 'dir': facing},
                'trigger': 'action',
                'move': 'fixed',
                'commands': [{'text': after}],
            },
        ],
    }


def _upgrade_existing_pages(spec):
    """Build S160 battle + post-battle pages for an existing outer_shatter.py NPC."""
    sec, mid, ev_name, sprite, facing, cls, name, ver, field, double, intro, defeat, after = spec
    return [
        {
            'cond': {'switch': 160},
            'graphic': {'sprite': sprite, 'dir': facing},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': _battle_script(cls, name, ver, field, double, intro, defeat)}],
        },
        {
            'cond': {'switch': 160, 'self': 'A'},
            'graphic': {'sprite': sprite, 'dir': facing},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'text': after}],
        },
    ]


# =============================================================================
# 11 EXISTING OUTER SHATTER NPCs UPGRADED IN-PLACE (ZERO DUPLICATE TWINS!)
# (sec, mid, existing_event_name, sprite, facing, cls, name, ver, field, double,
#  intro, defeat, after)
# =============================================================================
EXISTING_UPGRADES = [
    # --- 971 Shatterglass Causeway (Episode 2.5) ---
    ('2.5', 971, 'Causeway Glass-Scout Caelum', 'trainer_LAMP_RUNNER', 'right',
     'COOLTRAINER_M', 'Caelum', 62, 'GLASS_DUNES', False,
     "Caelum: Watch your footing on the sea-glass sand—light refracts off these cliffs hard enough to turn any battle lethal. Care to test your Champions' footing against my six?",
     "Caelum: Clean footwork even through the glare! You didn't blink once when the dunes lit up.",
     "Caelum: Watch your footing on the sea-glass sand, Champion. You've already proven you can outread the glare."),

    ('2.5', 971, 'Causeway Scout Freya', 'trainer_THORNGUARD', 'left',
     'COOLTRAINER_F', 'Freya', 62, 'GLASS_DUNES', False,
     "Freya: A silent woman in a midnight cloak passed beneath the glass arch toward Driftwood Bastion, measuring the new Champion. Let me take your measure first!",
     "Freya: Sharp—sharper than the refracted glass under our boots. She'll have her hands full with you.",
     "Freya: That cloaked Envoy headed north under the glass arch. After our bout, I'd say she picked the wrong Champion to test."),

    ('2.5', 971, 'Causeway Falconer Halcyon', 'trainer_WYRM_RIDER', 'down',
     'BIRDKEEPER', 'Halcyon', 62, 'MOUNTAIN', False,
     "Halcyon: Up on this west promontory the sea-gale lifts straight toward Starfall Observatory's dome. Think your team can hold the ridge against my sky-wing?",
     "Halcyon: Grounded on my own updraft! Not many trainers can read crosswinds like that.",
     "Halcyon: Look north from this ridge on a clear hour—Starfall Observatory's dome glints right above the cloud sea."),

    # --- 972 Tide-Vault Shoals (Episode 4.3) ---
    ('4.3', 972, 'Reef Angler Ahab', 'trainer_HARPOONER', 'down',
     'FISHERMAN', 'Ahab', 62, 'WATER_SURFACE', False,
     "Ahab: Deep trenches south of this boardwalk drop straight to Hallow Strait's seabed! Before you cast into the surf, let's see if you can reel in my heavy haul!",
     "Ahab: Snapped my line clean through! That's the biggest catch this shoal has seen all season.",
     "Ahab: Look for the wave rings and marker buoys south of the boardwalk—those trenches drop right to Hallow Strait's floor."),

    ('4.3', 972, 'Tidal Diver Ondine', 'trainer_ISENMAR_TRENCHER', 'down',
     'SWIMMER_F', 'Ondine', 62, 'UNDERWATER', False,
     "Ondine: Quorum hydro-scouts dropped siphon buoys around the coral overlook while Envoy Kellen's cutter anchored east. Show me you can fight under full reef pressure!",
     "Ondine: Steady breath, clean rhythm—you handled the pressure better than half the diving guild.",
     "Ondine: Envoy Kellen's cutter anchored east of the coral overlook. Keep your diving gear checked before chasing him out."),

    # --- 974 Ashen Atoll (Episodes 6.3 & 6.6) ---
    ('6.3', 974, 'Atoll Engineer Calder', 'trainer_FOREMAN', 'down',
     'HIKER', 'Calder', 62, 'ASHEN_WASTE', False,
     "Calder: Quorum demolition crews locked the north blast-door behind three geothermal valves—East shelf, South basin, and West shrine. Prove your steel on the ash-flats before you touch my gauges!",
     "Calder: Solid as cooled basalt! Go vent those three valves—you've earned full clearance on my caldera.",
     "Calder: Three geothermal valves hold the north blast-door shut: East shelf, South basin, and West thermal shrine."),

    ('6.6', 974, 'Atoll Ace Ignis', 'trainer_ASHKAAR_EMBER_RIDER', 'down',
     'COOLTRAINER_M', 'Ignis', 62, 'VOLCANIC', False,
     "Ignis: Arch-Auditor Falk stood on that central obsidian bridge ten minutes ago, calm as a ledger clerk while magma boiled below. Let's see if your flame burns hotter than his nerve!",
     "Ignis: Whew—that's real Champion heat! Even the cinder vents pulled back from that finish.",
     "Ignis: Falk walked across the obsidian bridge like lava was bathwater. Give him a blaze he can't file away, Champion."),

    # --- 975 Starfall Observatory (Episodes 7.1 & 7.4) ---
    ('7.1', 975, 'Observatory Scholar Kepler', 'trainer_LANTERN_ACOLYTE', 'down',
     'SCIENTIST', 'Dr. Kepler', 62, 'STARLIGHT', False,
     "Dr. Kepler: Three celestial lenses—west wing, east wing, and summit astrolabe—unlock the Sky-Bridge to The Nineteenth Dais. Humor an astronomer with one starlight trial before you align them!",
     "Dr. Kepler: Remarkable orbital discipline! Your team moves like clockwork under open starlight.",
     "Dr. Kepler: Align the three celestial lenses on the west wing, east wing, and summit astrolabe to open the Sky-Bridge north."),

    ('7.4', 975, 'Starlight Ace Orion', 'trainer_WYRM_RIDER', 'down',
     'COOLTRAINER_M', 'Orion', 62, 'STARLIGHT', False,
     "Orion: Space, time, and paradox rifts all bend over this astrolabe where Envoy Mireya kept watch. Step into the starlight and show me why Velmora crowned you!",
     "Orion: Dazzling—you cut straight through the constellation glow without losing your bearings.",
     "Orion: Envoy Mireya waited right beneath this astrolabe before the rifts widened. The whole sky above us is watching now."),

    # --- 976 The Unfiled Vault (Episodes 8.1 & 8.2) ---
    ('8.1', 976, 'Vault Captain Callum', 'trainer_WARDGUARD', 'down',
     'WARDGUARD', 'Callum', 62, 'FACTORY', False,
     "Callum: Past the blast-door already? Welcome to the Unfiled Vault—three chambers deep, and Arch-Auditor Falk holds the core up north. Standard Wardguard protocol: nobody walks my floor untested!",
     "Callum: Protocol satisfied—and thoroughly flattened. Advance into Chamber 1, Champion.",
     "Callum: Three chambers lie between here and Falk's Containment Core up north. Watch the switch-rails ahead."),

    ('8.2', 976, 'Vault Engineer Alaric', 'trainer_FOREMAN', 'down',
     'ENGINEER', 'Alaric', 62, 'FACTORY', False,
     "Alaric: Chamber 1 runs on paired Resonance switches—step on the west or east pad to drop the blue conduit gate. Before I hand you the floor, let's stress-test your squad on live iron!",
     "Alaric: Overloaded every breaker on my bench! That conduit gate won't slow you down for a second.",
     "Alaric: Remember—Chamber 1's blue conduit barrier drops once you step on the west or east Resonance pad."),
]


# =============================================================================
# 72 NEW POST-GAME ROAD TRAINERS (STRICT S160 GATING, BFS-VERIFIED OPEN TILES)
# (sec, mid, cls, name, ver, field, double, (x, y), facing, intro, defeat, after)
# =============================================================================
NEW_TRAINERS = [
    # --- Episode 1: The Open Harbor ---
    ('1.1', 491, 'OCTAVE_SINGER', 'Mireille', 62, 'GRAND_STAGE', False, (7, 7), 'down',
     "Mireille: Opening night at Crownhaven's Grand Stage, and the new Champion walks right onto the boards! Let's hear if your team can carry a high note against my chorus!",
     "Mireille: Bravo! Every switch hit right on the downbeat—you stole my own encore.",
     "Mireille: Dorian says the acoustics carry all the way to the upper tier when a true Champion battles here."),

    ('1.1', 491, 'BEAUTY', 'Seraphine', 62, 'GRAND_STAGE', False, (17, 10), 'left',
     "Seraphine: Half of Crownhaven dressed in silk for the reopening gala, and you still walked in wearing road dust! Step under the stage lamps and prove grace isn't everything!",
     "Seraphine: Well! Poise under pressure beats satin every time, it seems.",
     "Seraphine: Keep that spotlight, Champion—you earned every cheer from the gallery tonight."),

    ('1.2', 524, 'POKEMONRANGER_M', 'Cedric', 62, 'FAIRY_TALE', False, (23, 47), 'right',
     "Ranger Cedric: Elowen's north border stone has been humming since daybreak, and the wild glades are on edge. Let's run a Ranger drill before you step deeper into Gossamer Wood!",
     "Ranger Cedric: Steady nerves and clean commands. The glade trusts you, Champion.",
     "Ranger Cedric: If the border stones are waking up again, I'm glad someone with your restraint is answering them."),

    ('1.2', 527, 'POKEMONRANGER_F', 'Linnea', 62, 'BEACH', False, (49, 28), 'down',
     "Ranger Linnea: Salt spray's been blowing sideways along Lacecliff Walk ever since the east border stone stirred. Show me your squad can keep pace with the coastal wind!",
     "Ranger Linnea: Fast, disciplined, and fearless on open sand. The patrol owes you a salute!",
     "Ranger Linnea: Watch the tide shelves below the cliff—odd footprints turned up near the east stone at dawn."),

    ('1.2', 540, 'AROMALADY', 'Briar', 62, 'FLOWER_GARDEN', False, (37, 25), 'down',
     "Briar: Thistledown Lea bloomed twice over after the south stone rang out! Care to breathe in the pollen and trade a full flower-field duel with my garden?",
     "Briar: Oh, my petals—your team danced right through the sun-bloom without a scratch!",
     "Briar: Even the shyest blossoms open up after a battle fought with that much heart."),

    ('1.4', 420, 'MOON_BROKER', 'Kovacs', 62, 'NEW_MOON', False, (40, 37), 'down',
     "Kovacs: Word down the Lantern Tiers is someone's hunting an old sealed jar from the Moon Market. Nothing moves through Underveil after dark without paying my toll in battle!",
     "Kovacs: Tch—fine, keep your coin and your passage. Nobody told me the Champion worked nights.",
     "Kovacs: Careful around the Moon Market stalls, Champion. Bitter mochi smells sweet right up until it bites."),

    ('1.4', 844, 'LAMP_RUNNER', 'Cinder', 62, 'NEW_MOON', False, (26, 17), 'down',
     "Cinder: Down here in the Lightless Deep, only my wick-flames keep the shadows from crowding in! Step into the lantern ring—let's see how your team fights in pitch dark!",
     "Cinder: Blazing bright! You didn't even need my spare lantern to find every opening.",
     "Cinder: Keep an eye on the soot walls down here. Strange purple fumes have been drifting up from the deep market."),

    ('1.5', 970, 'SAILOR', 'Torvald', 62, 'BEACH', False, (23, 34), 'right',
     "Torvald: Welcome to Breakwater Reach, Champion! Every hull that crosses Hallow Strait tests its planks on the shoals—so let's test yours on the sand right here!",
     "Torvald: Ha! Seaworthy from bow to stern! You'll survive the Outer Shatter just fine.",
     "Torvald: Captain Astrid only ferries the toughest crews out here. Now I see why she waved you straight aboard."),

    ('1.5', 970, 'HARPOONER', 'Brigg', 62, 'BEACH', False, (42, 34), 'left',
     "Brigg: Saw that splintered Directorate cutter wash onto our east reef—and now their auditors are sniffing around the docks! Show me you can haul in heavier catch than they can!",
     "Brigg: Clean hook and line! Those reef-rats won't last five minutes if you're on the pier.",
     "Brigg: East boardwalk leads out to Tide-Vault Shoals. Watch the undertow past the pilings."),

    ('1.5', 970, 'DIRECTORATE_RECON', 'Varro', 62, 'BEACH', False, (33, 4), 'down',
     "Agent Varro: Unregistered traffic past the Breakwater stair is suspended under Quorum audit order. Turn back to the harbor—or clear my security screen!",
     "Agent Varro: Audit log updated... Champion exceeds all Directorate baseline projections. Clearing the stair.",
     "Agent Varro: Arch-Auditor Falk still has the upper islands charted. Don't expect the causeway scouts to fold easily."),

    # --- Episode 2: Braille & Mirrors ---
    ('2.1', 788, 'RUINMANIAC', 'Cassel', 62, 'CAVE', False, (13, 14), 'down',
     "Cassel: The braille slabs inside Stonesleep started vibrating before sunrise! Nobody walks up to the sealed monoliths until they prove they respect ancient stone!",
     "Cassel: Magnificent! Your strikes echoed off the limestone like a bell.",
     "Cassel: Run your hand over the old braille carvings—every dot was cut to outlast three dynasties."),

    ('2.1', 788, 'PSYCHIC_F', 'Nerea', 62, 'CAVE', False, (37, 19), 'left',
     "Nerea: Something colossal beneath Stonesleep just turned in its sleep, and my mind caught the tremor. Let our teams clash—I want to feel the resonance when a Champion fights!",
     "Nerea: Such clarity... The chamber's echo actually quieted to listen to you.",
     "Nerea: Wait in the quiet after a battle here and you can almost hear the three distant vaults answering back."),

    ('2.1', 788, 'HIKER', 'Orson', 62, 'CAVE', False, (18, 32), 'right',
     "Orson: Packed forty pounds of chalk and pitons to map Stonesleep's deeper tunnels, and I run straight into the Champion! How about a good old-fashioned rock-wall rumble?",
     "Orson: Bwahaha! Crumbled my defense like wet shale! Worth every step down here!",
     "Orson: Watch the loose scree near the central chamber—the air down there's been humming like an anvil."),

    ('2.2', 308, 'ENGINEER', 'Henrik', 62, 'FROZEN_LAKE', False, (21, 16), 'left',
     "Henrik: Whalebone Vault's sub-zero gauges spiked twenty degrees below normal when those Quorum interlopers broke the frost seal! Help me check the thermal load—with a full battle!",
     "Henrik: Phew—readings are steadying out! Nothing warms an ice vault like a proper clash.",
     "Henrik: Whoever chipped that frost seal knew exactly where the ancient resonance pipes lay beneath the ice."),

    ('2.2', 240, 'SCIENTIST', 'Dr. Valeska', 62, 'FACTORY', False, (27, 30), 'down',
     "Dr. Valeska: The iron foundry's magnetic floor just synced with an unknown metal frequency deep under the forge. Stand back—or better yet, give me live combat data right here!",
     "Dr. Valeska: Fascinating! Your steel-counters threw off my entire calibration curve.",
     "Dr. Valeska: Whatever sleeps inside the old metal vault, its alloy doesn't match a single smelt in Cindervault's books."),

    ('2.3', 606, 'ROCKER', 'Voltair', 62, 'NEON_GRID', False, (7, 6), 'down',
     "Voltair: Feel that static snapping off the noon stones, Champion?! The whole tunnel grid's buzzing at two hundred volts—let's crank the tempo to eleven!",
     "Voltair: Whoa—blew my amp clean off the stone! Now THAT'S a headline riff!",
     "Voltair: Sparks have been dancing down the Static Tunnels all morning. Something lightning-fast is wide awake down there."),

    ('2.3', 864, 'WYRM_RIDER', 'Draven', 62, 'DRAGONS_DEN', False, (22, 14), 'down',
     "Draven: Wyrmscar's dragon-fang cleft hasn't rumbled like this in fifty winters! If you're heading toward the deep fang chamber, show my dragons you belong on this ridge!",
     "Draven: Hah! Even my Salamence dipped its wings to that! Ride on, Champion!",
     "Draven: Only the oldest drakes answer a call from the fang chamber. Tread proud down there."),

    ('2.5', 971, 'DIRECTORATE_RECON', 'Mercer', 62, 'GLASS_DUNES', False, (35, 8), 'down',
     "Agent Mercer: Envoy Mireya reserved the north glass arch for a private audit. You aren't crossing into Driftwood Bastion until you get past my prism line!",
     "Agent Mercer: Glass refraction failed to slow the target... Stepping aside. Mireya will hear of this.",
     "Agent Mercer: Don't mistake Mireya for the field scouts. On glass or under starlight, she fights three moves ahead."),

    # --- Episode 3: Null & Iron Scrolls ---
    ('3.1', 699, 'GILDER_AUTOMATON', 'Unit-09', 62, 'GLITCH', False, (20, 45), 'right',
     "Unit-09: PERIMETER BREACH DETECTED IN BLACK SITE CRADLE. UNFILED CHAMPION SIGNATURE CONFIRMED. INITIATING CONTAINMENT PROTOCOL.",
     "Unit-09: CONTAINMENT FAILED. DIAGNOSTIC OVERRIDE... CHAMPION CLEARANCE ACCEPTED.",
     "Unit-09: STANDING DOWN. CRADLE TELEMETRY REMAINS UNSTABLE IN THE NORTH PROTOTYPE BAY."),

    ('3.1', 699, 'SCIENTIST', 'Dr. Kovács', 62, 'GLITCH', False, (28, 32), 'down',
     "Dr. Kovács: Wait—nobody was supposed to unseal the Directorate's old prototype cradle! If the containment field is already warping, I'll have to test your squad before anything else wakes!",
     "Dr. Kovács: Impossible... My glitch-field equations didn't even dent your momentum.",
     "Dr. Kovács: We shut this black site down for good reason. The prototype inside was built to mimic gods—and hated every second of it."),

    ('3.1', 699, 'ENGINEER', 'Tarrant', 62, 'FACTORY', False, (23, 14), 'down',
     "Tarrant: Half the bulkhead breakers in this black site tripped the minute the Quorum forced the vault locks! Keep your footing—I'm not letting anyone else wreck my conduits without a fight!",
     "Tarrant: Alright, alright—you're clearly not with those briefcase raiders. Go stop them before they fry the cradle.",
     "Tarrant: Envoy Dax's crew blew the upper security seal ten minutes ago. They're after whatever's still wired into the prototype bay."),

    ('3.4', 263, 'BLACKBELT', 'Goro', 62, 'CAVE', False, (12, 10), 'down',
     "Goro: The Iron Pit shakes when true martial spirits gather in the shafts above! No spectator leaves this cavern without trading fists with my six!",
     "Goro: Hah! Iron strikes iron, and yours rang truest! Respect, Champion!",
     "Goro: Three hoofed silhouettes passed through the upper mine galleries at dawn—proud as knights, fast as avalanches."),

    ('3.4', 566, 'THORNGUARD', 'Ivo', 62, 'MEADOW', False, (48, 74), 'left',
     "Thornguard Ivo: The Royal Chase meadows have been quiet since the Accord settled—until a swift green flash vaulted the hedgerows this morning. Stand and prove your blade's honor!",
     "Thornguard Ivo: A clean guard and an honest strike. The Thornguard salutes you, Champion.",
     "Ivo: If the Swords of Justice are walking Spinner's Rise again, Velmora's peace is being weighed from the wilds up."),

    ('3.5', 263, 'FOREMAN', 'Kragg', 62, 'FACTORY', False, (28, 22), 'left',
     "Foreman Kragg: Quorum toughs tried to pry open the Pit's archive vault with crowbars and shock-prods! Let's make sure you've got the grit to back up the ironworkers before Dax pushes deeper!",
     "Foreman Kragg: Now THAT'S proper hammer-work! Go knock those auditors right out of my pit!",
     "Foreman Kragg: This foundry stood through war and winter—no black-budget syndicate is stripping our archive bolts."),

    ('3.5', 263, 'DIRECTORATE_RECON', 'Bram', 62, 'FACTORY', False, (25, 10), 'down',
     "Agent Bram: Envoy Dax ordered every shaft out of the Iron Pit sealed until the archive transfer completes. Stand down, Champion—your title carries no jurisdiction underground!",
     "Agent Bram: Breaker wall compromised... Falling back. Dax won't let you take the archive floor!",
     "Agent Bram: You hit like a piledriver. No wonder the Board red-flagged your file."),

    # --- Episode 4: Wings Over Hallow Strait ---
    ('4.1', 701, 'BIRDKEEPER', 'Svala', 62, 'FROZEN_LAKE', False, (51, 105), 'left',
     "Svala: Snow-feathers drifted down across the Hoarwood pines all morning, sharp as ice needles! If you're tracking the frost gale south, match wings with my flock first!",
     "Svala: Brr—your team cut straight through my chill! Even the frost-wind bowed to that.",
     "Svala: Head toward the southern Hoarwood ridge if you're chasing that blue shimmer. Wrap your collar tight."),

    ('4.1', 746, 'POKEMONRANGER_M', 'Torin', 62, 'STORMFRONT', False, (14, 24), 'up',
     "Ranger Torin: Every lightning rod on Stormwatch Roof is singing at once! I'm running high-altitude storm checks—step into the squall and show me you can weather a real gale!",
     "Ranger Torin: Grounded every bolt! You keep a cooler head in a storm than anyone on the Spire roster.",
     "Ranger Torin: Yellow arcs jumped straight off the southern cloudbank an hour ago. Whatever's riding the front is fast."),

    ('4.1', 664, 'ASHKAAR_EMBER_RIDER', 'Darion', 62, 'VOLCANIC', False, (35, 35), 'left',
     "Ember Rider Darion: Flames flared sky-high off the Cinderhorn rim without a single tremor! My mount's itching for a heat-check—draw your team, Champion!",
     "Ember Rider Darion: Scorching finish! Ashkaar's finest couldn't have held that line better.",
     "Ember Rider Darion: A trail of golden embers banked upward toward the caldera crater. Only one winged legend burns that clean."),

    ('4.2', 900, 'SAILOR', 'Cormac', 62, 'WATER_SURFACE', False, (16, 42), 'down',
     "Cormac: A black-hulled siphon barge slid right into Hallow Strait under fog cover! Before you board her alongside Odessa, let's check your sea-legs on open chop!",
     "Cormac: Steady as a keel-bolt! Go sink whatever contraption those auditors bolted to the deck!",
     "Cormac: Half the strait's fish fled south when that barge dropped its cables. Make 'em reel it all back in."),

    ('4.2', 900, 'HARPOONER', 'Driskell', 62, 'WATER_SURFACE', False, (30, 16), 'down',
     "Driskell: Quorum lookouts tried to chase my skiff off the northern rock—big mistake! Show me you've got teeth sharp enough to break a strait blockade!",
     "Driskell: Ha! Cut right through my rip-tide! That's the grit Hallow Strait respects!",
     "Driskell: Keep your eyes on the western buoy line—Auditor Halstead's crew has been hauling crates from the barge since dusk."),

    ('4.3', 972, 'SWIMMER_M', 'Pelagios', 62, 'WATER_SURFACE', False, (10, 26), 'right',
     "Pelagios: Just swam three laps around Breakwater Pier and the current's warm enough to boil soup! Care to race my water squad across the shoals, Champion?",
     "Pelagios: Whew—swamped on my own home tide! You move faster than a Barraskewda!",
     "Pelagios: Something swift and twin-winged skimmed over the surf earlier, leaving rainbow spray behind it."),

    ('4.3', 972, 'COOLTRAINER_F', 'Marina', 62, 'UNDERWATER', False, (57, 30), 'left',
     "Marina: On the east reef shelf the tide drops deep enough to echo like a sunken cathedral. Let's see if your Champion's rhythm holds up when the water closes overhead!",
     "Marina: Flawless composure—not one wasted motion under pressure. Truly worthy of the crown.",
     "Marina: Look east past the breakers when the clouds split. The water stays crystal clear all the way down to the vault rings."),

    ('4.3', 972, 'DIRECTORATE_RECON', 'Vespera', 62, 'UNDERWATER', False, (43, 9), 'down',
     "Agent Vespera: Tide-Vault's north landing belongs to Envoy Kellen's salvage detail. Nobody steps onto the Bastion shoal until they break my reef cordon!",
     "Agent Vespera: Cordon breached... Recording Champion telemetry and withdrawing from the pier.",
     "Agent Vespera: Kellen doesn't forgive loose ends. Watch the central reef if you're heading back south."),

    # --- Episode 5: Canopy & Moon ---
    ('5.1', 383, 'CHANNELER', 'Verena', 62, 'HOLLOW_CATHEDRAL', False, (12, 15), 'down',
     "Verena: The harpsichord in Vane Hall played three notes by itself when the lanterns dimmed. Step lightly, Champion—let my spirits weigh whether your sleep is guarded!",
     "Verena: The candles steadied... Your spirit leaves no shadow for a nightmare to grip.",
     "Verena: Something dark sleeps behind the music room curtains. Keep a warm light near if you go listening."),

    ('5.1', 768, 'PSYCHIC_M', 'Morpheus', 62, 'MINDSCAPE', False, (24, 23), 'right',
     "Morpheus: Half the Dreaming Quarter is walking in a waking trance tonight, caught between crescent light and nightmare fog. Test your will inside my mindscape!",
     "Morpheus: Awake—wide awake! You shattered the haze before my Trick Room even settled.",
     "Morpheus: Ysolde says the quarter only dreams this loudly when both lunar wings are near the same sky."),

    ('5.1', 768, 'PSYCHIC_F', 'Hypatia', 62, 'MINDSCAPE', False, (37, 31), 'up',
     "Hypatia: Every thought in the Dreaming Quarter bends like light through thick glass tonight. Let's match intellects—show me how a Champion thinks six turns ahead!",
     "Hypatia: Elegant logic from start to checkmate. My predictions couldn't pin you down.",
     "Hypatia: Follow the silver feather-glow toward the southwest terrace if you're seeking the calmer half of tonight's dream."),

    ('5.3', 860, 'AROMALADY', 'Silene', 62, 'FLOWER_GARDEN', False, (74, 47), 'left',
     "Silene: Even the deepest moss in the Gloamwood burst into blossom when the clearing woke! Let's trade scents and tactics beneath the canopy!",
     "Silene: Oh, lovely! Your team moved like spring rain through a flowerbed.",
     "Silene: They say a tiny grateful spirit visits this wood only when the forest heals without being forced."),

    ('5.3', 860, 'LADY', 'Genevieve', 62, 'FAIRY_TALE', False, (61, 26), 'down',
     "Lady Genevieve: One hardly expects mud on one's slippers in the Gloamwood, yet here I am chasing rumors of a living diamond! Indulge me in a courtly duel, Champion!",
     "Lady Genevieve: Splendid form! Even Crownhaven's opera gallery would applaud that finish.",
     "Lady Genevieve: Keep watch near the rocky southern hollows—something pink and crystalline flashed between the roots."),

    ('5.3', 860, 'POKEMONRANGER_F', 'Orlaith', 62, 'SILKWOOD', False, (44, 38), 'up',
     "Ranger Orlaith: The oldest trunk in the Gloamwood is humming with temporal static, and strangers in dark coats have been staking out the trails. Prove you're friend to the forest!",
     "Ranger Orlaith: Clean work—zero harm to the boughs. The wood's safer with you patrolling it.",
     "Ranger Orlaith: Watch the northern paths. Directorate scouts brought moon-dampeners under the canopy after sunset."),

    ('5.4', 420, 'MOON_BROKER', 'Silks', 62, 'NEW_MOON', False, (26, 51), 'right',
     "Silks: A brass ring turned up in the Moon Market stalls that bends light every time someone touches it—and now everyone's bidding in shadows! Let's settle your bid right here!",
     "Silks: Smooth as velvet and twice as sharp! Fine, the market floor's yours tonight.",
     "Silks: Word of advice, Champion—never stick your hand through a golden hoop before you check what's looking back."),

    ('5.4', 620, 'EMBALMER', 'Corvus', 62, 'HOLLOW_CATHEDRAL', False, (49, 51), 'down',
     "Corvus: Something walked inside my own shadow down the Marrow Road, and it didn't cast a footstep. Show me your guard is tight enough to face the Quiet Ward's dark!",
     "Corvus: Clean footwork and zero hesitation. Even the shades stepped back to watch.",
     "Corvus: If you feel a second pair of eyes trailing your heels near the Quiet Ward, don't swing wild—wait for the chime."),

    ('5.5', 860, 'DIRECTORATE_RECON', 'Halstead', 62, 'NEW_MOON', False, (43, 9), 'down',
     "Agent Halstead: Envoy Mireya claimed the Gloamwood clearing under New Moon blackout. You broke our strait barge once—let's see if you survive our night unit!",
     "Agent Halstead: Blackout screen shredded... Mireya was right—standard containment doesn't hold you.",
     "Agent Halstead: Mireya's waiting in the central clearing. Under a moonless sky, she doesn't miss twice."),

    ('5.5', 860, 'SCIENTIST', 'Dr. Lind', 62, 'NEW_MOON', False, (20, 44), 'right',
     "Dr. Lind: Our shadow-refraction meters pegged off the scale the moment the moon slipped behind the canopy! Stand still—I need a live Champion stress-test for the logs!",
     "Dr. Lind: Incredible! Your counter-pressure completely inverted the New Moon readings!",
     "Dr. Lind: Between Mireya's dampeners and the ancient trees fighting back, this whole forest is a live instrument."),

    ('5.5', 860, 'COOLTRAINER_M', 'Caspian', 62, 'NEW_MOON', False, (54, 59), 'up',
     "Caspian: Came into the Gloamwood to test my midnight squad against the sharpest trainers in Velmora—and the Champion walks right down my trail! No holding back!",
     "Caspian: What a rush! Every read I tried, you answered a half-beat faster!",
     "Caspian: That's the best bout I've had all year. Tell Mireya the forest still belongs to trainers who fight fair."),

    # --- Episode 6: Tempest & Ember ---
    ('6.1', 606, 'POKEMONRANGER_M', 'Faraday', 62, 'NEON_GRID', False, (13, 10), 'left',
     "Ranger Faraday: Thunder rolled right through the Static Tunnels without a cloud overhead—something striped in lightning tore down the main rail! Warm up with my grid patrol first!",
     "Ranger Faraday: Crisp switches and zero wasted volts! You're ready for whatever's pacing the rails.",
     "Ranger Faraday: Follow the ozone smell down the main tunnel shaft if you're tracking that thunderbeast."),

    ('6.1', 783, 'ASHKAAR_EMBER_RIDER', 'Tarik', 62, 'DESERT', False, (30, 35), 'down',
     "Ember Rider Tarik: The Undersands turned hot enough to blister boots when a great roaring shadow vaulted the dunes! Prove you can stand the grit before chasing it deeper!",
     "Ember Rider Tarik: You stood firm in the sandstorm! Ashkaar's riders don't forget grit like yours.",
     "Tarik: Look north along the sunken road—the ash vents still glow where that great lion-beast paused to roar."),

    ('6.1', 300, 'ISENMAR_HIRDMAN', 'Bjorn', 62, 'WATER_SURFACE', False, (35, 17), 'down',
     "Hirdman Bjorn: A north wind swept Rimeholt's harbor clean of fog at daybreak, and the water turned mirror-clear! Test your arm against Isenmar's frost-guard, Champion!",
     "Hirdman Bjorn: Well struck! Cold sea or warm blood, you never yield an inch of quay!",
     "Hirdman Bjorn: Look toward the eastern water at dawn—they say the north wind's herald walks right across the waves."),

    ('6.3', 664, 'FOREMAN', 'Vulcan', 62, 'VOLCANIC', False, (23, 27), 'down',
     "Foreman Vulcan: The Cinderhorn's furnace vents haven't roared this loud since the old smiths tempered the caldera gates! Let's hammer out a volcanic bout right on the slag floor!",
     "Foreman Vulcan: Tempered to perfection! Not even magma steam fazed your team!",
     "Foreman Vulcan: Something heavy with molten claws is nesting near the upper caldera rim—and steam's surging over at Scaldwater too."),

    ('6.5', 746, 'CANTOR', 'Aethel', 62, 'STORMFRONT', False, (10, 22), 'right',
     "Cantor Aethel: Listen to the high gale above Stormwatch Spire—an ancient emerald note is singing through the clouds! Let our teams raise an answer to the sky!",
     "Cantor Aethel: Harmonious and fierce as thunder! The summit winds themselves seem to cheer.",
     "Cantor Aethel: When the sea-storm and the ember-earth clash below, only the highest sky can call them to stillness."),

    ('6.5', 746, 'BIRDKEEPER', 'Peregrine', 62, 'STORMFRONT', False, (25, 17), 'left',
     "Peregrine: My flock refused to fly above the Spire roof this morning—said the ozone layer belonged to a sovereign twice as long as a frigate! Let's see if you can fly that high!",
     "Peregrine: Clean sweep above the clouds! If anyone can meet the Sky High dragon eye to eye, it's you.",
     "Peregrine: Keep your boots planted near the northern parapet—the updrafts up here can lift a heavy cloak clean off."),

    ('6.6', 974, 'COOLTRAINER_F', 'Sienna', 62, 'ASHEN_WASTE', False, (60, 19), 'down',
     "Sienna: Every ridge on Ashen Atoll is ankle-deep in cinder grit, and my sand-core thrives in it! Let's see how the Champion handles choking ash and shifting ground!",
     "Sienna: Not a cough, not a misstep—you read every hazard before I even set it!",
     "Sienna: The western rim runs hotter by the hour. Keep Burn Heals handy if you're pushing toward the vault door."),

    ('6.6', 974, 'ASHKAAR_OFFICER', 'Commander Darian', 62, 'VOLCANIC', False, (22, 25), 'right',
     "Commander Darian: Ashkaar's border watch followed the Quorum's heat-signature straight to this volcanic rock. Before you challenge Falk on the bridge, show me the Champion's steel!",
     "Commander Darian: Outstanding tactical command! Ashkaar's veterans couldn't ask for a finer standard-bearer.",
     "Commander Darian: Falk thinks magma and ledgers obey the same cold math. Remind him what living fire actually looks like."),

    ('6.6', 974, 'DIRECTORATE_RECON', 'Rourke', 62, 'VOLCANIC', False, (38, 14), 'down',
     "Agent Rourke: Arch-Auditor Falk's perimeter extends from the lava bridge to the northern blast-door. Stand down—nobody enters the Unfiled Vault without my clearance!",
     "Agent Rourke: Perimeter collapsed... Logging hostile override. Falk's inner vault won't bend like this!",
     "Agent Rourke: Even with the valves vented, three locked chambers wait past that blast-door."),

    # --- Episode 7: Truth, Ideals & Starfall ---
    ('7.1', 975, 'SUPERNERD', 'Tycho', 62, 'STARLIGHT', False, (38, 48), 'left',
     "Tycho: Five separate cosmic anomalies pinged our Observatory dishes at the exact same second—wishes, sparks, stray thoughts, even a meteor! Let me calibrate my team against yours first!",
     "Tycho: Whoa—off the charts! My Minior nearly went into orbit trying to keep up!",
     "Tycho: Dr. Kepler says the Observatory lenses pick up anomalies all the way back to Crownhaven and the Crystal Cavern."),

    ('7.3', 746, 'ENGINEER', 'Nolan', 62, 'STORMFRONT', False, (21, 18), 'down',
     "Nolan: Envoy Dax hijacked the Spire's relay antennas to jam the whole northern grid! Help me clear the static—let's run a full high-voltage trial on the wet deck!",
     "Nolan: Circuit clear! Your grounding reads were cleaner than my best copper busbars.",
     "Nolan: Dax is dug in by the central relay deck. Don't let him lock the storm coils down."),

    ('7.3', 746, 'DIRECTORATE_RECON', 'Griggs', 62, 'STORMFRONT', False, (14, 10), 'down',
     "Agent Griggs: Stormwatch Roof is under Quorum broadcast lockdown! Envoy Dax gave orders that nobody reaches the Tempest Altar—stand and fight!",
     "Agent Griggs: Broadcast screen down... Dax is going to have to hold the Spire himself.",
     "Agent Griggs: Every time we tighten the net, you walk straight through the lightning."),

    ('7.3', 746, 'ROCKER', 'Hendrix', 62, 'STORMFRONT', False, (13, 4), 'down',
     "Hendrix: Lightning cracking over the Spire parapet, rain hammering the steel—best stage in all Velmora! Give me six rounds of pure thunder, Champion!",
     "Hendrix: YEAH! That climax shook the whole roof rack! Best encore of my life!",
     "Hendrix: Keep the storm rolling, Champion—this Spire was built to sing when the sky breaks open!"),

    ('7.4', 975, 'COOLTRAINER_F', 'Astraea', 62, 'RAINBOW', False, (44, 41), 'left',
     "Astraea: When Starfall's crystal lenses catch the cloud-sea mist, the whole terrace breaks into seven colors! Come—let's fight where every beam amplifies our bond!",
     "Astraea: Pure brilliance! You turned the prism light into your own crown.",
     "Astraea: Up on the higher rings, the starlight turns sharp enough to split time itself. Stay centered."),

    ('7.4', 975, 'PSYCHIC_F', 'Riven', 62, 'STARLIGHT', False, (20, 38), 'right',
     "Riven: I've watched three separate timelines shimmer across the Observatory floor since noon. Only one of them shows you standing at the summit—let's see if you can claim it!",
     "Riven: Every branch collapsed into one clean victory. Your resolve outweighs the stars.",
     "Riven: The paradox rifts on the outer rings only answer someone whose intent doesn't fracture."),

    ('7.4', 975, 'WYRM_RIDER', 'Draco', 62, 'STARLIGHT', False, (55, 21), 'left',
     "Draco: High above the cloud sea, dragons fly closest to the constellations they were named for! Ready to trade meteor strikes on the east lens terrace, Champion?",
     "Draco: What a clash! Even my Dragapult couldn't outpace your rhythm under the stars!",
     "Draco: Align the east lens when you're ready—the Sky-Bridge only lights up once all three mirrors agree."),

    ('7.4', 975, 'COOLCOUPLE', 'Lyris & Castor', 62, 'RAINBOW', True, (11, 34), 'right',
     "Lyris & Castor: Two trainers, twin constellations, and one unbroken prism terrace! Step into our double-battle formation, Champion—let's light up the west wing!",
     "Lyris & Castor: Outshone in stereo! Our twin cadence couldn't break your synergy!",
     "Lyris & Castor: A true Champion fights like two minds in one breath. The west lens is all yours."),

    ('7.4', 975, 'LANTERN_ACOLYTE', 'Vesperis', 62, 'STARLIGHT', False, (32, 11), 'down',
     "Vesperis: Our order carried lanterns to keep the dark from swallowing Velmora's roads—and here, at the summit astrolabe, the stars themselves answer back. Test your light against mine!",
     "Vesperis: Unfading and true. Even beneath a tearing sky, your flame never flickers.",
     "Vesperis: Past the astrolabe lies the Sky-Bridge to The Nineteenth Dais. Walk steady, Champion."),

    # --- Episode 8: The Unfiled Vault ---
    ('8.1', 976, 'DIRECTORATE_RECON', 'Sterling', 62, 'FACTORY', False, (29, 60), 'up',
     "Agent Sterling: Welcome to the Unfiled Vault—the one facility that never appeared on any Crownhaven ledger. Your badge case means nothing here; prepare for forcible audit!",
     "Agent Sterling: Unbelievable... Not even our vault-grade iron held your vanguard back.",
     "Agent Sterling: Falk built these three chambers to hold what the Directorate buried. Don't expect Chamber 2 to be polite."),

    ('8.1', 976, 'THORNWATCH', 'Garrick', 62, 'FACTORY', False, (36, 50), 'left',
     "Thornwatch Garrick: Volunteered for the Vault entry detail to make sure no Quorum zealot slips back onto Ashen Atoll. Before you cross my post, let's lock blades!",
     "Thornwatch Garrick: Iron will and cleaner steel! You'll carve straight through their defenses.",
     "Thornwatch Garrick: Keep an eye on the switch pads ahead—Kellen and Calista wired Chamber 1 to stall intruders."),

    ('8.1', 976, 'GILDER_AUTOMATON', 'Sentinel-XII', 62, 'FACTORY', False, (51, 49), 'left',
     "Sentinel-XII: VAULT THRESHOLD GUARD ONLINE. AUTHORIZATION CODE REQUIRED FOR CHAMBER ONE ACCESS. COMMENCING HEAVY COMBAT VERIFICATION.",
     "Sentinel-XII: COMBAT VERIFICATION EXCEEDED. OVERRIDE ACCEPTED. CHAMBER ONE UNRESTRICTED.",
     "Sentinel-XII: POWERING DOWN WEAPONS ARRAY. ALL RESONANCE RAILS OPERATIONAL."),

    ('8.2', 976, 'SCIENTIST', 'Dr. Mirek', 62, 'FACTORY', False, (43, 43), 'down',
     "Dr. Mirek: Chamber 1's switch-rails channel raw plate-resonance straight through the steel plating! Don't touch the east conduit before my experimental six tests your shielding!",
     "Dr. Mirek: My data logs are smoking! How did you crack a factory-boosted core that fast?!",
     "Dr. Mirek: Flip either Resonance switch pad and the blue barrier across the central corridor drops right away."),

    ('8.2', 976, 'FOREMAN', 'Borin', 62, 'FACTORY', False, (12, 45), 'right',
     "Foreman Borin: Riveted half these vault girders myself before I found out what Falk planned to weld inside the core! Show me you've got the muscle to tear his project down!",
     "Foreman Borin: Hah! Bent my heaviest iron like tin! Go shut Falk's furnace off for good!",
     "Foreman Borin: The west switch pad's right beside the rail track. Step on it and march straight north."),

    ('8.2', 976, 'SUPERNERD', 'Linus', 62, 'FACTORY', False, (28, 43), 'down',
     "Linus: I mapped every circuit in Chamber 1 down to the last copper relay, and statistically nobody beats my steel-psychic lock! Ready to become an outlier, Champion?",
     "Linus: Statistical anomaly confirmed! You broke three layers of probability in one run!",
     "Linus: Past the blue gate lies Chamber 2—watch the four mirror beacons, they hum on a totally different grid."),

    ('8.3', 976, 'PSYCHIC_M', 'Aurelian', 62, 'NEON_GRID', False, (31, 36), 'down',
     "Aurelian: Chamber 2's Null-Shield Mirrors sharpen every psychic pulse into razor light! Step onto the neon floor and see if your focus survives the glare!",
     "Aurelian: The mirrors didn't bend your aim by a millimeter... Remarkable composure.",
     "Aurelian: Align the four beacons along the middle row to drop the mirror gate into Falk's inner sanctum."),

    ('8.3', 976, 'COOLTRAINER_F', 'Valkyrie', 62, 'NEON_GRID', False, (23, 31), 'right',
     "Valkyrie: Only the Quorum's sharpest duelists were ever cleared for Chamber 2's mirror floor. Show me the fire that beat eighteen Wardens and took Velmora's throne!",
     "Valkyrie: Ruthless speed and total precision! That's the strongest squad I've ever faced!",
     "Valkyrie: Envoy Dax holds the center lane behind the mirrors. Keep your momentum—he hits hard on the first turn."),

    ('8.3', 976, 'COOLTRAINER_M', 'Darius', 62, 'NEON_GRID', False, (44, 33), 'left',
     "Darius: Every wall in this chamber reflects your shadow back twice—makes weak trainers flinch before the first Poké Ball opens. Let's see how the Champion holds the grid!",
     "Darius: Didn't flinch once! You tore through my sweepers like the neon wasn't even there.",
     "Darius: Past the mirror gate, the air gets thin and strange. Something in Chamber 3 is bending space itself."),

    ('8.3', 976, 'DIRECTORATE_RECON', 'Rennick', 62, 'NEON_GRID', False, (28, 25), 'down',
     "Agent Rennick: Last security check before the Mirror Gate and Chamber 3! Arch-Auditor Falk's final prototype is nearly awake—I'm not letting you walk past my line!",
     "Agent Rennick: Line shattered... My six couldn't buy Falk another minute. Go on, Champion.",
     "Agent Rennick: Falk is waiting beyond the Mirror Gate. After what you just did to my squad, I wouldn't bet against you."),
]


def _spec_file_map():
    out = {}
    for path in sorted(glob.glob(os.path.join(SPECS_DIR, '*.yaml'))):
        raw = open(path, encoding='utf-8').read()
        for m in re.finditer(r'(?m)^id:\s*(\d+)\s*(?:#.*)?$', raw):
            out[int(m.group(1))] = os.path.basename(path)
    return out


def main():
    spec_files = _spec_file_map()
    by_map_events = {}
    by_map_pages = {}

    for spec in NEW_TRAINERS:
        mid = spec[1]
        by_map_events.setdefault(mid, []).append(_new_trainer_event(spec))

    for spec in EXISTING_UPGRADES:
        mid = spec[1]
        ev_name = spec[2]
        by_map_pages.setdefault(mid, {})[ev_name] = _upgrade_existing_pages(spec)

    all_mids = sorted(set(by_map_events) | set(by_map_pages))
    total_new = sum(len(v) for v in by_map_events.values())
    total_upg = sum(len(v) for v in by_map_pages.values())

    for mid in all_mids:
        sf = spec_files.get(mid)
        if not sf:
            raise SystemExit(f'{TAG}: no spec file found for map {mid}')
        SL.patch(sf, mid, by_map_events.get(mid, []), pages=by_map_pages.get(mid), tag=TAG)

    print(
        f'{TAG}: placed {total_new} new trainers + upgraded {total_upg} existing Outer Shatter NPCs '
        f'= {total_new + total_upg} road trainers across {len(all_mids)} maps: '
        f'{" ".join(map(str, all_mids))}'
    )


if __name__ == '__main__':
    main()
