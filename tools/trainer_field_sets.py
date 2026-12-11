#!/usr/bin/env python3
"""Teams for the trainers who fight on the fields added 2026-12-09 (Reuben: "make sure the trainers are also updated
for the fields"). Edits pbs/trainers.txt in place: moves, items and abilities inside existing blocks, plus a few new
blocks (a second team for a trainer who is fought on two different fields, and the two Black Site researchers).

    python3 -I tools/trainer_field_sets.py            apply (safe to run again: a second run changes nothing)
    python3 -I tools/trainer_field_sets.py --check    exit 1 if pbs/trainers.txt does not already match

Species, levels, natures, IVs and EVs of existing teams are left as they are. Every move was checked against the
species' learnset (python3 -I tools/validate_trainers.py reports a move a species cannot learn as an error).

WHO FIGHTS WHERE (the map side is mapgen/layouts/story_new_fields.py; the fields are plugins/Prismfall Field Effects/14x):

  CHESS_BOARD   Wardguard Aldous, the Crownhaven rung of the Grounds Ladder (Core 030), in the Court of Wardens.
                The lead is a Pawn, the last a Queen; on Hard the middle one is the King.
  STARLIGHT     Cloudstair Summit (726) at night: Bird Keeper Aquila, Cool Trainer Vela. Sovereign's Ascent Summit
                (886) at night: Riders Hjal & Ama (their second team, version 1); Tansy keeps her team (it already
                carries Signal Beam and Dazzling Gleam). By day these maps are Mountain, so the teams work on both.
  DEEP_EARTH    Wyrmscar Rift (864): Riders Hjal & Ama (version 0), the Rift-Guard (ASHKAAR_SOLDIER_M Soldier 2).
  CITY          The Smokestack Parade (811): Engineer Maeve, Scientist Ilkley, Directorate agent Penrose.
  BACK_ALLEY    The Long Drop (672): Burglar Latch, Cue Ball Dregs, Gambler Marlow.
  MIRROR_ARENA  Mirror Mere (742): Fisherman Lowell and Swimmer Ondine (their second teams, version 1: version 0 is
                fought at the Sump Docks and on the Drownings), Painter Odilon.
  GLITCH        Meridian Black Site (699): Researcher Halloway, Technician Fuse (new).
  SWAMP         (2026-12-11) The Grey Saltings (541): Sailor Morrow, Tuber Pip, Camper Ned. The Reedholms (580):
                Youngster Jorun, Breeder Solveig, Fisherman Tarjei, Sailor Aksel, Bird Keeper Sunniva. Leechman's Walk
                (640): Fisherman Gil, Ranger Fenella, Cue Ball Brakk, Bug Catcher Midge.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PBS = os.path.join(ROOT, 'pbs', 'trainers.txt')
ALL = (0, 100, 200)


def same(sets):
    """The same sets on Standard, Hard and Casual."""
    return {off: sets for off in ALL}


# The Rift Riders on Standard show the field's rules without stacking them: one crashing move that Gravity also
# makes unable to miss (Dragapult's Dragon Rush, x1.5), Altaria's Body Slam (x1.5), a slow blow (Baxcalibur's
# Avalanche, x1.3), a quick move that carries no weight (Ice Shard, x0.7), and the ace's Earthquake (x1.5) and Rock
# Slide (x1.3). Baxcalibur's Icicle Crash is kept for Hard: it is a crashing move, Gravity takes its miss chance
# away, and with it on Standard this pair beat six level-matched Pokemon 57 times in 60
# (tools/harness/measure_field_trainers.rb, 2026-12-10; docs/field_trainers_test/RATES.md has the numbers now).
RIFT_RIDERS = {
    'ALTARIA':    {'Moves': 'DRAGONCLAW,BODYSLAM,STEELWING,ROOST'},
    'BAXCALIBUR': {'Moves': 'GLAIVERUSH,AVALANCHE,BRICKBREAK,ICESHARD'},
    'DRAGAPULT':  {'Moves': 'DRAGONDARTS,PHANTOMFORCE,DRAGONRUSH,UTURN'},
    'SALAMENCE':  {'Moves': 'DRAGONCLAW,EARTHQUAKE,ROCKSLIDE,CRUNCH'},
}
RIFT_RIDERS_CASUAL = dict(RIFT_RIDERS, DRAGAPULT={'Moves': 'DRAGONDARTS,PHANTOMFORCE,SUCKERPUNCH,UTURN'})   # no Dragon Rush

# (trainer type, name, base version) -> {difficulty offset: {species: {key: value}}}
# Keys are PBS keys of a Pokemon: Moves, Item, Ability, Nature. A value of None removes the line.
EDITS = {
    # ---- Chess Board -------------------------------------------------------------------------------------------
    # First Impression and Shadow Sneak are gambits (x1.5); the Queen's attacks are x1.5 on top. On Hard Escavalier
    # is the King: every attack it makes has +1 priority, and it holds the rock that makes that hurt.
    ('WARDGUARD', 'Aldous', 0): {
        0:   {'FALINKS': {'Moves': 'CLOSECOMBAT,FIRSTIMPRESSION,ROCKSLIDE,THROATCHOP'},
              'GALLADE': {'Moves': 'CLOSECOMBAT,PSYCHOCUT,SHADOWSNEAK,LEAFBLADE'}},
        100: {'FALINKS': {'Moves': 'CLOSECOMBAT,FIRSTIMPRESSION,ROCKSLIDE,NORETREAT'},
              'ESCAVALIER': {'Moves': 'MEGAHORN,IRONHEAD,KNOCKOFF,SMARTSTRIKE', 'Item': 'KINGSROCK'},
              'GALLADE': {'Moves': 'CLOSECOMBAT,PSYCHOCUT,SHADOWSNEAK,SWORDSDANCE'}},
        200: {'FALINKS': {'Moves': 'BRICKBREAK,MEGAHORN,ROCKTOMB,THROATCHOP'},        # Casual: one gambit, the Queen's
              'GALLADE': {'Moves': 'BRICKBREAK,PSYCHOCUT,SHADOWSNEAK,LEAFBLADE'}},
    },
    # ---- Starlight (night) / Mountain (day) ---------------------------------------------------------------------
    # Dark moves are x1.5 under the stars; Night Slash is moonlight (x1.5), Draco Meteor a star move (x2), Moonlight
    # heals 3/4. Brave Bird, Rock Slide, Tailwind and Stone Edge are the Mountain's by day.
    ('BIRDKEEPER', 'Aquila', 0): same({
        'CORVIKNIGHT': {'Moves': 'BRAVEBIRD,IRONHEAD,UTURN,ROOST'},
        'BRAVIARY':    {'Moves': 'BRAVEBIRD,CLOSECOMBAT,ROCKSLIDE,TAILWIND'},
        'MANDIBUZZ':   {'Moves': 'FOULPLAY,KNOCKOFF,AIRSLASH,ROOST'},
        'AERODACTYL':  {'Moves': 'STONEEDGE,CRUNCH,EARTHQUAKE,AERIALACE'},
    }),
    ('COOLTRAINER_F', 'Vela', 0): same({
        'VULLABY':   {'Moves': 'FOULPLAY,DARKPULSE,AIRSLASH,ROOST'},
        'HONCHKROW': {'Moves': 'NIGHTSLASH,SUCKERPUNCH,BRAVEBIRD,ROOST'},
        'NOIVERN':   {'Moves': 'DRACOMETEOR,AIRSLASH,FLAMETHROWER,MOONLIGHT'},
        'DRAGONITE': {'Moves': 'DRAGONCLAW,EXTREMESPEED,EARTHQUAKE,ROOST'},
    }),
    # ---- Deep Earth ---------------------------------------------------------------------------------------------
    # Gravity grounds every dragon here, so the team leans on it: Dragon Rush, Body Slam, Icicle Crash and Body Press
    # (crashing moves x1.5), Rock Slide (x1.3), and Earthquake (Ground x1.5). Nothing that needs the air.
    # TUNED 2026-12-10 (tools/harness/measure_field_trainers.rb): the first version gave three of the four
    # Earthquake and Salamence a Dragon Dance, and an ordinary route pair then beat six level-matched Pokemon nine
    # times in ten (it had been losing nine in ten in the Cave). On Standard and Casual only the ace carries
    # Earthquake and nobody sets up; Hard keeps the heavier version.
    ('COOLCOUPLE', 'Hjal & Ama', 0): {
        0:   RIFT_RIDERS,
        100: {'ALTARIA':    {'Moves': 'DRAGONRUSH,EARTHQUAKE,BODYSLAM,ROOST'},
              'BAXCALIBUR': {'Moves': 'GLAIVERUSH,ICICLECRASH,EARTHQUAKE,BODYPRESS'},
              'DRAGAPULT':  {'Moves': 'DRAGONDARTS,PHANTOMFORCE,DRAGONRUSH,UTURN'},
              'SALAMENCE':  {'Moves': 'DRAGONCLAW,EARTHQUAKE,ROCKSLIDE,DRAGONDANCE'}},
        200: RIFT_RIDERS_CASUAL,
    },
    # No sky reaches the Rift: Solar Power, Drought and Solar Beam had nothing to work with. Ancient Power and Rock
    # Slide are the earth's (x1.3), Low Kick trips a foe that weighs double (x1.5).
    # TUNED 2026-12-10: with Low Kick on Haxorus (x1.5 here, and every target weighs double) his two Pokemon beat
    # six level-matched ones 26 times in 30 (5 in 30 before). On Standard Haxorus keeps the set it had (its Rock Slide is the earth's already, x1.3) and Charizard
    # brings the one new move, Ancient Power; Hard has Earthquake and Low Kick, without the Dragon Dance.
    ('ASHKAAR_SOLDIER_M', 'Soldier', 2): {
        0:   {'CHARIZARD': {'Moves': 'FLAMETHROWER,AIRSLASH,ANCIENTPOWER,FOCUSBLAST', 'Ability': 'BLAZE'},
              'HAXORUS':   {'Moves': 'DRAGONCLAW,ROCKSLIDE,POISONJAB,PROTECT'}},
        100: {'CHARIZARD': {'Moves': 'FLAMETHROWER,AIRSLASH,ANCIENTPOWER,FOCUSBLAST', 'Ability': 'BLAZE'},
              'HAXORUS':   {'Moves': 'DRAGONCLAW,EARTHQUAKE,ROCKSLIDE,LOWKICK'},
              'NINETALES': {'Moves': 'FLAMETHROWER,ENERGYBALL,ENCORE,PROTECT', 'Ability': 'FLASHFIRE'}},
        200: {'CHARIZARD': {'Moves': 'FLAMETHROWER,AIRSLASH,ANCIENTPOWER,PROTECT', 'Ability': 'BLAZE'}},
    },
    # ---- City ---------------------------------------------------------------------------------------------------
    # Smog never misses and leaves a bad poison; Body Slam, Rapid Spin, Facade and Extreme Speed are physical Normal
    # (x1.5); Flash Cannon, Iron Head and Sludge Bomb are x1.3; Smokescreen drops a stage more. Porygon2 eats its
    # berry and Recycles it for a stat. Mightyena's Thief takes the fight into the Back Alley, where its Crunch and
    # Houndoom's are x1.5.
    ('ENGINEER', 'Maeve', 0): same({
        'TORKOAL':   {'Moves': 'SMOG,BODYSLAM,LAVAPLUME,SMOKESCREEN'},
        'CAMERUPT':  {'Moves': 'EARTHPOWER,LAVAPLUME,FLASHCANNON,BODYSLAM'},
        'COALOSSAL': {'Moves': 'HEATCRASH,STONEEDGE,RAPIDSPIN,BODYPRESS'},
    }),
    ('SCIENTIST', 'Ilkley', 0): same({
        'ELECTIVIRE': {'Moves': 'WILDCHARGE,FACADE,ICEPUNCH,EARTHQUAKE'},
        'PORYGON2':   {'Moves': 'TRIATTACK,ICEBEAM,RECYCLE,RECOVER', 'Item': 'SITRUSBERRY'},
        'MAGNEZONE':  {'Moves': 'FLASHCANNON,THUNDERBOLT,TRIATTACK,VOLTSWITCH'},
    }),
    ('MERIDIAN_DIRECTORATE', 'Penrose', 0): same({
        'HOUNDOOM':    {'Moves': 'FLAMETHROWER,CRUNCH,NASTYPLOT,SLUDGEBOMB'},
        'MIGHTYENA':   {'Moves': 'CRUNCH,SUCKERPUNCH,PLAYROUGH,THIEF'},
        'CORVIKNIGHT': {'Moves': 'BRAVEBIRD,IRONHEAD,IRONDEFENSE,SCARYFACE'},
    }),
    # ---- Back Alley ---------------------------------------------------------------------------------------------
    # Knives (Night Slash, Cross Poison, X-Scissor, Psycho Cut, Metal Claw, Dragon Claw) and stingers (Poison Jab)
    # are x1.5; physical Dark x1.5; Thief x2 when it has something to take (none of these three holds an item);
    # Pickpocket gets +1 Attack on entry. Marlow's Loudred is the gamble: Hyper Voice brings the watch and turns
    # the alley into the City, where its Body Slam and Stomp are the boosted moves.
    ('BURGLAR', 'Latch', 0): same({
        'VAROOM':    {'Moves': 'SMOG,POISONJAB,IRONHEAD,SCREECH'},
        'TINKATUFF': {'Moves': 'METALCLAW,THIEF,BRUTALSWING,ROCKTOMB', 'Ability': 'PICKPOCKET'},
        'DRAPION':   {'Moves': 'NIGHTSLASH,CROSSPOISON,XSCISSOR,KNOCKOFF'},
    }),
    ('CUEBALL', 'Dregs', 0): same({
        'MEDITITE':  {'Moves': 'FAKEOUT,HIGHJUMPKICK,ZENHEADBUTT,BULLETPUNCH'},
        'SCRAGGY':   {'Moves': 'CRUNCH,BRICKBREAK,POISONJAB,BEATUP'},
        'TOXICROAK': {'Moves': 'POISONJAB,SUCKERPUNCH,CROSSCHOP,XSCISSOR'},
    }),
    ('GAMBLER', 'Marlow', 0): same({
        'LOUDRED':    {'Moves': 'HYPERVOICE,BODYSLAM,STOMP,SCREECH'},
        'ABSOL':      {'Moves': 'NIGHTSLASH,PSYCHOCUT,SUCKERPUNCH,SWORDSDANCE'},
        'KROOKODILE': {'Moves': 'CRUNCH,EARTHQUAKE,DRAGONCLAW,THIEF'},
    }),
    # ---- Mirror Arena -------------------------------------------------------------------------------------------
    # Light never misses and is x1.5 (Dazzling Gleam, Signal Beam, Lumina Crash is not on the list but Psybeam and
    # Ice Beam are reflected beams: x2 into a hidden target). Flash drops accuracy two stages, and every stage the
    # foe has lost is a stage of critical-hit chance for this team. Screens last longer and hide their user.
    ('PAINTER', 'Odilon', 0): same({
        'ESPATHRA':  {'Moves': 'LUMINACRASH,DAZZLINGGLEAM,SHADOWBALL,REFLECT'},
        'GOLDUCK':   {'Moves': 'ICEBEAM,PSYBEAM,SCALD,FLASH'},
        'GARDEVOIR': {'Moves': 'SIGNALBEAM,DAZZLINGGLEAM,PSYCHIC,CALMMIND'},
        'FLORGES':   {'Moves': 'MOONBLAST,DAZZLINGGLEAM,ENERGYBALL,LIGHTSCREEN'},
    }),
    # ---- Swamp (2026-12-11) -------------------------------------------------------------------------------------
    # The mud takes a stage of Speed from every grounded Pokemon every turn, unless it swims (Swift Swim), runs (Quick
    # Feet), flies or is rooted. Mud and murk moves (Mud Bomb, Mud Shot, Mud-Slap, Muddy Water, Surf, Brine, Smack
    # Down, Sludge Wave, Gunk Shot) are x1.5; Poison x1.5 into a grounded target; Sleep Powder never misses and the
    # swamp saps sleepers; Aqua Ring heals double; Gooey takes two stages; Dry Skin drinks the murk. Earthquake x0.25,
    # Explosion fails. Levels stay early on the Grey Saltings: level-up moves and the odd tutor move, nothing more.
    # The Grey Saltings (541), Chapter 2.
    ('SAILOR', 'Morrow', 0): same({
        'FINNEON':    {'Moves': 'WATERGUN,BRINE,GUST,RAINDANCE'},
        'REMORAID':   {'Moves': 'WATERGUN,MUDSHOT,PSYBEAM,FOCUSENERGY'},
        'CRABRAWLER': {'Moves': 'BUBBLEBEAM,ROCKSMASH,MUDSLAP,LEER'},
    }),
    ('TUBER_F', 'Pip', 0): same({
        'SURSKIT':  {'Moves': 'BUBBLEBEAM,MUDSHOT,QUICKATTACK,SWEETSCENT'},
        'MINCCINO': {'Moves': 'SING,ECHOEDVOICE,MUDSLAP,CHARM'},
    }),
    ('CAMPER', 'Ned', 0): {
        0:   {'BUNNELBY': {'Moves': 'MUDSHOT,MUDSLAP,DOUBLEKICK,QUICKATTACK'},
              'NACLI':    {'Moves': 'SMACKDOWN,MUDSHOT,HEADBUTT,HARDEN'}},
        100: {'BUNNELBY': {'Moves': 'MUDSHOT,MUDSLAP,DOUBLEKICK,QUICKATTACK'},
              'NACLI':    {'Moves': 'SMACKDOWN,MUDSHOT,HEADBUTT,HARDEN'}},
        200: {'BUNNELBY': {'Moves': 'MUDSHOT,MUDSLAP,TACKLE,QUICKATTACK'},          # Casual's Lv 17: no Double Kick yet
              'NACLI':    {'Moves': 'SMACKDOWN,MUDSHOT,HEADBUTT,HARDEN'}},
    },
    # The Reedholms (580), Chapter 5. Paldean Wooper's Sludge Wave twice turns the swamp into the Corrosive Mire.
    ('YOUNGSTER', 'Jorun', 0): same({
        'AZURILL': {'Moves': 'SLAM,BUBBLEBEAM,MUDSLAP,CHARM'},
        'WOOPER':  {'Moves': 'MUDSHOT,SLUDGEWAVE,YAWN,POISONTAIL'},
        'WHISMUR': {'Moves': 'ECHOEDVOICE,STOMP,ROAR,MUDSLAP'},
        'FURRET':  {'Moves': 'SLAM,SURF,FURYSWIPES,QUICKATTACK'},
    }),
    ('POKEMONBREEDER', 'Solveig', 0): same({
        'OSHAWOTT': {'Moves': 'RAZORSHELL,WATERPULSE,BRINE,FOCUSENERGY'},
        'MUDKIP':   {'Moves': 'MUDDYWATER,MUDSHOT,TAKEDOWN,PROTECT'},
        'PIPLUP':   {'Moves': 'BRINE,FURYATTACK,AQUARING,BUBBLEBEAM'},
        'SQUIRTLE': {'Moves': 'AQUATAIL,BITE,AQUARING,RAPIDSPIN'},
    }),
    ('FISHERMAN', 'Tarjei', 0): same({
        'WIGLETT': {'Moves': 'MUDDYWATER,MUDSLAP,AQUAJET,SLAM', 'Ability': 'GOOEY'},
        'LUVDISC': {'Moves': 'WATERPULSE,DRAININGKISS,AQUARING,SWEETKISS'},
        'LOMBRE':  {'Moves': 'MUDDYWATER,MEGADRAIN,KNOCKOFF,LEECHSEED'},
    }),
    ('SAILOR', 'Aksel', 0): same({
        'LOTAD':    {'Moves': 'BUBBLEBEAM,MEGADRAIN,MUDDYWATER,MIST'},
        'DEWPIDER': {'Moves': 'BUBBLEBEAM,BUGBITE,BITE,AQUARING'},
        'SHELLDER': {'Moves': 'BRINE,AURORABEAM,ICESHARD,RAZORSHELL'},
    }),
    # Fliers never sink: Sunniva's birds and bugs keep their Speed while the player's walkers lose theirs.
    ('BIRDKEEPER', 'Sunniva', 0): same({
        'ZUBAT':      {'Moves': 'POISONFANG,AIRCUTTER,BITE,SUPERSONIC'},
        'BUTTERFREE': {'Moves': 'SLEEPPOWDER,AIRSLASH,BUGBUZZ,PSYBEAM'},
        'MOTHIM':     {'Moves': 'PSYBEAM,GUST,POISONPOWDER,ROOST'},
    }),
    # Leechman's Walk (640), Act II. Hisuian Qwilfish's Barb Barrage and Skuntank's Gunk Shot hit grounded targets
    # x1.5 (Gunk Shot x1.5 again as murk); Victreebel holds the Telluric Seed (roots: it never sinks) and never misses
    # with Sleep Powder; Croagunk's Dry Skin drinks the murk.
    ('FISHERMAN', 'Gil', 0): same({
        'CLAUNCHER': {'Moves': 'WATERPULSE,AURASPHERE,MUDDYWATER,SMACKDOWN'},
        'CLAMPERL':  {'Moves': 'WHIRLPOOL,BRINE,AQUARING,IRONDEFENSE'},
        'QWILFISH':  {'Moves': 'BARBBARRAGE,BRINE,TOXICSPIKES,PINMISSILE'},
        'LANTURN':   {'Moves': 'DISCHARGE,BRINE,AQUARING,CONFUSERAY'},
    }),
    ('POKEMONRANGER_F', 'Fenella', 0): same({
        'QUILLADIN':  {'Moves': 'SEEDBOMB,BODYSLAM,MUDSHOT,BULKUP'},
        'CARNIVINE':  {'Moves': 'SEEDBOMB,CRUNCH,SLEEPPOWDER,INGRAIN'},
        'VICTREEBEL': {'Moves': 'LEAFBLADE,SLUDGEBOMB,SLEEPPOWDER,STRENGTHSAP', 'Item': 'TELLURICSEED'},
    }),
    ('CUEBALL', 'Brakk', 0): same({
        'CROAGUNK':  {'Moves': 'POISONJAB,SUCKERPUNCH,LOWKICK,TOXIC', 'Ability': 'DRYSKIN'},
        'PRIMEAPE':  {'Moves': 'CROSSCHOP,RAGEFIST,SMACKDOWN,SCREECH'},
        'SKUNTANK':  {'Moves': 'GUNKSHOT,NIGHTSLASH,SUCKERPUNCH,TOXIC'},
    }),
    ('BUGCATCHER', 'Midge', 0): same({
        'SEVIPER': {'Moves': 'POISONJAB,CRUNCH,COIL,HAZE'},
        'SWALOT':  {'Moves': 'SLUDGEBOMB,YAWN,ENCORE,GASTROACID'},
    }),
}

# New blocks: a copy of an existing block under a new version, with its own sets (and natures where the role changes).
# (type, name, base version to copy) -> (new base version, LoseText, {species: {key: value}})
COPIES = {
    # The summit exhibition under the stars. Draco Meteor is x2 there, Moonblast x1.3, and two of the four turn
    # special to use them. By day the summit is Mountain and they are four dragons with good moves.
    # TUNED 2026-12-10: three Draco Meteors at x2 were the whole fight (six level-matched Pokemon won two in ten).
    # Only the ace has the meteor now; the others have Dragon Pulse, and Baxcalibur no Dragon Dance.
    ('COOLCOUPLE', 'Hjal & Ama', 0): (1, "Hjal: The stars had it. Ama: They usually do.", {
        'ALTARIA':    {'Moves': 'MOONBLAST,DRAGONPULSE,FLAMETHROWER,ROOST', 'Nature': 'MODEST'},
        'BAXCALIBUR': {'Moves': 'GLAIVERUSH,ICICLECRASH,EARTHQUAKE,ICESHARD'},
        'DRAGAPULT':  {'Moves': 'DRAGONPULSE,SHADOWBALL,FLAMETHROWER,THUNDERBOLT', 'Nature': 'TIMID'},
        'SALAMENCE':  {'Moves': 'DRACOMETEOR,DRAGONCLAW,EARTHQUAKE,FIREBLAST', 'Nature': 'NAIVE'},
    }),
    # The Mirror Mere. Bubble Beam, Ice Beam and Psybeam are reflected beams; Dazzling Gleam is light; Gallade
    # hides behind Double Team and Greninja behind Smokescreen, and both turn the stages into critical hits.
    ('FISHERMAN', 'Lowell', 0): (1, "The Mere gave you the true cast, and me the other one.", {
        'LUDICOLO': {'Moves': 'BUBBLEBEAM,ICEBEAM,GIGADRAIN,FAKEOUT'},
        'ESPATHRA': {'Moves': 'LUMINACRASH,DAZZLINGGLEAM,PSYBEAM,LIGHTSCREEN'},
        'GALLADE':  {'Moves': 'PSYCHOCUT,CLOSECOMBAT,SHADOWSNEAK,DOUBLETEAM'},
        'GRENINJA': {'Moves': 'ICEBEAM,DARKPULSE,WATERSHURIKEN,SMOKESCREEN'},
    }),
    ('SWIMMER_F', 'Ondine', 0): (1, "I dived for my reflection and came up with yours.", {
        'COMFEY':    {'Moves': 'DRAININGKISS,DAZZLINGGLEAM,LEECHSEED,LIGHTSCREEN'},
        'GARDEVOIR': {'Moves': 'PSYBEAM,DAZZLINGGLEAM,MYSTICALFIRE,CALMMIND'},
        'PRIMARINA': {'Moves': 'ICEBEAM,MOONBLAST,SPARKLINGARIA,BUBBLEBEAM'},
        'FLORGES':   {'Moves': 'MOONBLAST,DAZZLINGGLEAM,PSYCHIC,CALMMIND'},
    }),
}

# Brand-new trainers: (type, name) -> (LoseText, [(species, level, {key: value})]) at Standard; Hard is +1 level and
# IV 20, Casual -1 level and IV 0 / EV 0, as the route trainers around them are.
# The Glitch field reads category by type and has one Special stat. So: Blissey attacks (its Fire, Ice and Electric
# moves run on its 135 Sp. Def), Alakazam's elemental punches are special moves, Umbreon's Crunch runs on its Sp. Def,
# and Snorlax's Self-Destruct halves the target's Defense.
NEW = {
    ('SCIENTIST', 'Halloway'): ("The model said you would lose. The model is still reading.", [
        ('BLISSEY', 56,  {'Moves': 'FLAMETHROWER,ICEBEAM,THUNDERBOLT,SOFTBOILED', 'Ability': 'NATURALCURE', 'Nature': 'CALM'}),
        ('PORYGON2', 57, {'Moves': 'TRIATTACK,ICEBEAM,THUNDERBOLT,RECOVER', 'Ability': 'TRACE', 'Nature': 'BOLD'}),
        ('ALAKAZAM', 58, {'Moves': 'PSYCHIC,FIREPUNCH,ICEPUNCH,ENERGYBALL', 'Ability': 'SYNCHRONIZE', 'Nature': 'TIMID'}),
    ]),
    ('SUPERNERD', 'Fuse'): ("It ran the old rules on me too. That's fair.", [
        ('UMBREON', 56, {'Moves': 'CRUNCH,DARKPULSE,PSYCHIC,MOONLIGHT', 'Ability': 'SYNCHRONIZE', 'Nature': 'CALM'}),
        ('ROTOM', 57,   {'Moves': 'THUNDERBOLT,DARKPULSE,WILLOWISP,VOLTSWITCH', 'Ability': 'LEVITATE', 'Nature': 'MODEST'}),
        ('SNORLAX', 58, {'Moves': 'BODYSLAM,EARTHQUAKE,FIREPUNCH,SELFDESTRUCT', 'Ability': 'THICKFAT', 'Nature': 'ADAMANT'}),
    ]),
}
NEW_AFTER = ('SUPERNERD', 'Nim')     # the new blocks go after this trainer's last block
NEW_COMMENT = '# Map 699 Meridian Black Site (the Glitch field; tools/trainer_field_sets.py)'

# Heading comments that name the field a trainer is fought on (old text -> new text; each old text occurs once).
COMMENTS = {
    "a Wardguard (Crownhaven). The capital's pavilions are a show ground: showpieces draw the applause (pavilion field :GRAND_STAGE)":
    "a Wardguard (Crownhaven). The Court of Wardens' floor is a board (field :CHESS_BOARD since 2026-12-09): his lead "
    "is the Pawn and his last the Queen; on Hard his third piece, Escavalier, is the King (King's Rock)",
}

ORDER = ['Name', 'Form', 'Shiny', 'Moves', 'Ability', 'AbilityIndex', 'Item', 'Nature', 'IV', 'EV']
SEP = '#-------------------------------'


def header(t, n, v):
    return '[%s,%s%s]' % (t, n, (',%d' % v) if v else '')


def find_block(lines, t, n, v):
    """(start, end): the header line and one past the block's last line; None if it is not there."""
    h = header(t, n, v)
    for i, l in enumerate(lines):
        if l.strip() == h:
            j = i + 1
            while j < len(lines) and not lines[j].startswith('[') and lines[j].strip() != SEP:
                j += 1
            return i, j
    return None


def set_keys(block, species, keys):
    """Sets PBS keys on the (first) Pokemon of that species in a block (a list of lines). Returns the new block."""
    out = list(block)
    start = next((i for i, l in enumerate(out) if re.match(r'^Pokemon\s*=\s*%s,' % species, l)), None)
    if start is None:
        raise SystemExit('trainer_field_sets: no %s in block %s' % (species, block[0]))
    end = start + 1
    while end < len(out) and out[end].startswith('    '):
        end += 1
    sub = out[start + 1:end]
    for key, val in keys.items():
        at = next((i for i, l in enumerate(sub) if re.match(r'^\s+%s\s*=' % key, l)), None)
        if val is None:
            if at is not None:
                del sub[at]
            continue
        line = '    %s = %s' % (key, val)
        if at is not None:
            sub[at] = line
            continue
        rank = ORDER.index(key)
        pos = 0
        for i, l in enumerate(sub):
            k = l.strip().split('=')[0].strip()
            if k in ORDER and ORDER.index(k) < rank:
                pos = i + 1
        sub.insert(pos, line)
    return out[:start + 1] + sub + out[end:]


def copy_block(block, t, n, new_v, lose, sets):
    out = [header(t, n, new_v)]
    for l in block[1:]:
        if l.startswith('#'):          # a "# Map ..." comment that trails the source block stays with the source
            continue
        out.append('LoseText = %s' % lose if l.startswith('LoseText') else l)
    for sp, keys in sets.items():
        out = set_keys(out, sp, keys)
    return out


def new_block(t, n, off, lose, mons):
    dl, iv = {0: (0, 8), 100: (1, 20), 200: (-1, 0)}[off]
    out = [header(t, n, off), 'LoseText = %s' % lose]
    for sp, lvl, keys in mons:
        out.append('Pokemon = %s,%d' % (sp, lvl + dl))
        for k in ORDER:
            if k in keys:
                out.append('    %s = %s' % (k, keys[k]))
        out.append('    IV = %d' % iv)
        if off == 200:
            out.append('    EV = 0')
    return out


def build(text):
    lines = text.split('\n')
    # 1. sets inside existing blocks
    for (t, n, base), per in EDITS.items():
        for off, sets in per.items():
            span = find_block(lines, t, n, base + off)
            if not span:
                raise SystemExit('trainer_field_sets: %s is not in pbs/trainers.txt' % header(t, n, base + off))
            block = lines[span[0]:span[1]]
            for sp, keys in sets.items():
                block = set_keys(block, sp, keys)
            lines[span[0]:span[1]] = block
    # 2. second teams: each new version goes straight after the block it copies (so Standard/Hard/Casual stay together
    #    under the base trainer), unless it is there already, in which case it is brought up to date.
    for (t, n, base), (new_base, lose, sets) in COPIES.items():
        made = []
        for off in ALL:
            src = find_block(lines, t, n, base + off)
            if not src:
                raise SystemExit('trainer_field_sets: %s is not in pbs/trainers.txt' % header(t, n, base + off))
            made.append(copy_block(lines[src[0]:src[1]], t, n, new_base + off, lose, sets))
        have = [find_block(lines, t, n, new_base + off) for off in ALL]
        if all(have):
            for span, block in sorted(zip(have, made), key=lambda p: -p[0][0]):
                trail = [l for l in lines[span[0]:span[1]] if l.startswith('#')]
                lines[span[0]:span[1]] = block + trail
            continue
        if any(have):
            raise SystemExit('trainer_field_sets: only some of %s 1/101/201 exist; fix pbs/trainers.txt by hand' % header(t, n, 0))
        last = find_block(lines, t, n, base + 200)
        trail = [l for l in lines[last[0]:last[1]] if l.startswith('#')]
        keep = [l for l in lines[last[0]:last[1]] if not l.startswith('#')]
        add = keep[:]
        for block in made:
            add += [SEP] + block
        lines[last[0]:last[1]] = add + trail
    # 3. the two Black Site researchers
    for (t, n), (lose, mons) in NEW.items():
        made = [new_block(t, n, off, lose, mons) for off in ALL]
        have = [find_block(lines, t, n, off) for off in ALL]
        if all(have):
            for span, block in sorted(zip(have, made), key=lambda p: -p[0][0]):
                trail = [l for l in lines[span[0]:span[1]] if l.startswith('#')]
                lines[span[0]:span[1]] = block + trail
            continue
        if any(have):
            raise SystemExit('trainer_field_sets: only some of %s exist; fix pbs/trainers.txt by hand' % header(t, n, 0))
        anchor = find_block(lines, NEW_AFTER[0], NEW_AFTER[1], 200)
        if not anchor:
            raise SystemExit('trainer_field_sets: anchor %s is not in pbs/trainers.txt' % header(NEW_AFTER[0], NEW_AFTER[1], 200))
        # A "# Map N ..." line heads the trainer that FOLLOWS it, so the new blocks go in front of the anchor's
        # trailing one, under a heading of their own.
        at = anchor[1]
        while at > anchor[0] and lines[at - 1].startswith('#'):
            at -= 1
        add = [NEW_COMMENT]
        for block in made:
            add += [SEP] + block
        lines[at:at] = add
    # 4. heading comments
    text = '\n'.join(lines)
    for old, new in COMMENTS.items():
        if new in text:
            continue
        if text.count(old) != 1:
            raise SystemExit('trainer_field_sets: heading comment not found once: %s' % old[:60])
        text = text.replace(old, new)
    return text


def main():
    text = open(PBS, encoding='utf-8').read()
    out = build(text)
    if '--check' in sys.argv:
        print('pbs/trainers.txt %s the field sets' % ('has' if out == text else 'DOES NOT have'))
        sys.exit(0 if out == text else 1)
    if out == text:
        print('pbs/trainers.txt already has the field sets; nothing to do')
        return
    open(PBS, 'w', encoding='utf-8').write(out)
    again = build(out)
    print('pbs/trainers.txt updated: %d trainers edited, %d second teams, %d new trainers%s'
          % (len(EDITS), len(COPIES), len(NEW), '' if again == out else '  (WARNING: a second run would change it again)'))


if __name__ == '__main__':
    main()
