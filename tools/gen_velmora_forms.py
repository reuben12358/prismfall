"""Velmoran forms (design/VELMORA_FORMS.md): builds pbs/pokemon_forms_velmora.txt, pbs/moves_velmora.txt and
pbs/abilities_velmora.txt from the spec below, checking that every move and ability exists, that each form keeps its
species' base stat total, and that the species has no form 1 already (a Mega or another regional form).
usage: python3 -I tools/gen_velmora_forms.py <base project PBS dir> pbs"""
import os, re, sys

BASE, OUT = sys.argv[1], sys.argv[2]


def sections(*names):
    out = {}
    for n in names:
        p = os.path.join(BASE, n)
        if not os.path.exists(p):
            continue
        cur = None
        for line in open(p, encoding='utf-8-sig'):
            line = line.rstrip('\n')
            m = re.match(r'^\[(.+)\]$', line)
            if m:
                cur = out.setdefault(m.group(1), {})
                continue
            if cur is not None and ' = ' in line and not line.startswith('#'):
                k, v = line.split(' = ', 1)
                cur[k.strip()] = v.strip()
    return out


SPECIES = sections('pokemon.txt', 'pokemon_Gen_9_Pack.txt')
TAKEN = {k.split(',')[0] + ',' + k.split(',')[1] for k in sections('pokemon_forms.txt', 'pokemon_forms_Gen_9_Pack.txt')}
MOVES = set(sections('moves.txt', 'moves_Gen_9_Pack.txt'))
ABILS = set(sections('abilities.txt', 'abilities_Gen_9_Pack.txt'))

# ---- new moves (existing function codes only) -------------------------------------------------------------
NEW_MOVES = [
    dict(id='LANTERNFRUIT', Name='Lantern Fruit', Type='FAIRY', Category='Special', Power=80, Accuracy=100,
         TotalPP=10, Target='NearOther', FunctionCode='LowerTargetAttack1', Flags='CanProtect,CanMirrorMove',
         EffectChance=30,
         Description="The user hurls a fruit that glows with stored light. The glare may also lower the target's Attack."),
    dict(id='HARPOONLANCE', Name='Harpoon Lance', Type='ICE', Category='Physical', Power=85, Accuracy=100,
         TotalPP=10, Target='NearOther', FunctionCode='TrapTargetInBattle', Flags='Contact,CanProtect,CanMirrorMove',
         EffectChance=100,
         Description="The user drives its barbed horn into the target like a harpoon. The target can't escape."),
    dict(id='SKYLANTERN', Name='Sky Lantern', Type='FLYING', Category='Special', Power=70, Accuracy=95,
         TotalPP=10, Target='NearOther', FunctionCode='RaiseUserSpAtk1', Flags='CanProtect,CanMirrorMove',
         EffectChance=100,
         Description="The user rises on a column of warm air and crashes down, glowing brighter. Raises the user's Sp. Atk."),
    dict(id='CINDERSONG', Name='Cinder Song', Type='FIRE', Category='Special', Power=90, Accuracy=100,
         TotalPP=10, Target='AllNearFoes', FunctionCode='BurnTarget', Flags='CanProtect,CanMirrorMove,Sound',
         EffectChance=10,
         Description="The user's wings hum a low note that fans cinders over the foes. This may also leave them with a burn."),
    dict(id='FLURRYJAB', Name='Flurry Jab', Type='FIGHTING', Category='Physical', Power=25, Accuracy=100,
         TotalPP=10, Target='NearOther', FunctionCode='HitTwoToFiveTimes',
         Flags='Contact,CanProtect,CanMirrorMove,Punching',
         Description="The user throws punches with all four fists, a heartbeat apart. It hits two to five times in a row."),
    dict(id='KNELL', Name='Knell', Type='GHOST', Category='Special', Power=70, Accuracy=100,
         TotalPP=10, Target='NearOther', FunctionCode='DoublePowerIfAllyFaintedLastTurn',
         Flags='CanProtect,CanMirrorMove,Sound',
         Description="The user tolls a mournful chime. If an ally fainted in the previous turn, this move's power is doubled."),
    # wave 2 (Reuben, 2026-12-13: "we should look into more velmoran forms, dont go overboard but definitely show love")
    dict(id='TOMBSTONE', Name='Tombstone', Type='ROCK', Category='Physical', Power=90, Accuracy=95,
         TotalPP=10, Target='NearOther', FunctionCode='EffectivenessIncludesGhostType', Flags='CanProtect,CanMirrorMove',
         Description="The user drops a carved grave slab on the target. It counts as Ghost type as well as Rock type, "
                     "so Normal types are unaffected."),
    dict(id='IRONVERDICT', Name='Iron Verdict', Type='STEEL', Category='Physical', Power=60, Accuracy=100,
         TotalPP=10, Target='NearOther', FunctionCode='DoublePowerIfTargetActed',
         Flags='Contact,CanProtect,CanMirrorMove',
         Description="The user hands down the Crown's sentence with an iron beak. If the target has already moved this "
                     "turn, the move's power is doubled."),
    dict(id='VESPERTOLL', Name='Vesper Toll', Type='STEEL', Category='Special', Power=70, Accuracy=100,
         TotalPP=10, Target='AllNearFoes', FunctionCode='None', Flags='CanProtect,CanMirrorMove,Sound',
         Description="The user rings its bell-tuned wings like the evening bells of the Basilica. The toll strikes "
                     "every opposing Pokemon."),
]
# wave 3 (Reuben, 2026-12-14: "generate more altforms, focus on the pokemon upto band B")
NEW_MOVES += [
    dict(id='SILTSHOCK', Name='Silt Shock', Type='ELECTRIC', Category='Special', Power=75, Accuracy=100,
         TotalPP=10, Target='NearOther', FunctionCode='LowerTargetAccuracy1', Flags='CanProtect,CanMirrorMove',
         EffectChance=30,
         Description="The user stirs up the riverbed and charges the silt. The cloud may also lower the target's accuracy."),
    dict(id='OWLSVIGIL', Name="Owl's Vigil", Type='DARK', Category='Special', Power=80, Accuracy=100,
         TotalPP=10, Target='NearOther', FunctionCode='LowerTargetSpDef1', Flags='CanProtect,CanMirrorMove',
         EffectChance=20,
         Description="The user stares, unblinking, out of the dark. The gaze may also lower the target's Sp. Def."),
    dict(id='CINDERBLOOM', Name='Cinder Bloom', Type='FIRE', Category='Special', Power=80, Accuracy=100,
         TotalPP=10, Target='NearOther', FunctionCode='BurnTarget', Flags='CanProtect,CanMirrorMove',
         EffectChance=20,
         Description="The user opens in a burst of glowing seeds that smoulder where they land. This may also leave the "
                     "target with a burn."),
    dict(id='FROSTWALTZ', Name='Frost Waltz', Type='ICE', Category='Special', Power=75, Accuracy=100,
         TotalPP=10, Target='NearOther', FunctionCode='LowerTargetSpeed1', Flags='CanProtect,CanMirrorMove,Dance',
         EffectChance=100,
         Description="The user glides around the target in a slow, freezing waltz. This also lowers the target's Speed."),
    dict(id='MIASMANOTE', Name='Miasma Note', Type='POISON', Category='Special', Power=75, Accuracy=100,
         TotalPP=10, Target='NearOther', FunctionCode='PoisonTarget', Flags='CanProtect,CanMirrorMove,Sound',
         EffectChance=30,
         Description="The user sings one low note through the bad air of the deep mines. This may also poison the target."),
]
NEW_ABILITIES = [
    dict(id='GLOAMHARVEST', Name='Gloam Harvest',
         Description="Restores a used Berry at the end of every turn. Its fruit ripens without sunlight."),
]
MOVES |= {m['id'] for m in NEW_MOVES}
ABILS |= {a['id'] for a in NEW_ABILITIES}

STEEL_ONLY = {'GYROBALL', 'HEAVYSLAM', 'IRONDEFENSE', 'FLASHCANNON', 'IRONHEAD', 'METALSOUND', 'STEELBEAM',
              'STEELROLLER', 'METALCLAW', 'BULLETPUNCH', 'IRONTAIL', 'AUTOTOMIZE', 'MIRRORSHOT', 'STEELWING'}
FLYING_ONLY = {'AERIALACE', 'AIRCUTTER', 'AIRSLASH', 'DUALWINGBEAT', 'FLY', 'HURRICANE', 'ROOST', 'STEELWING',
               'BRAVEBIRD', 'SKYATTACK', 'ACROBATICS', 'TWISTER', 'GUST', 'WHIRLWIND', 'BOUNCE', 'SKYDROP'}

# ---- the forms (stats HP, Atk, Def, SpA, SpD, Spe; written in PBS order HP,Atk,Def,Spe,SpA,SpD) --------------
FORMS = [
    dict(sp='TROPIUS', types='GRASS,FAIRY', stats=(104, 55, 80, 88, 95, 38),
         abil='HARVEST,SWEETVEIL', hidden='GLOAMHARVEST',
         moves='1,LEER,1,GROWTH,1,RAZORLEAF,1,LEAFSTORM,1,FAIRYWIND,6,SWEETSCENT,10,STOMP,16,MAGICALLEAF,'
               '21,DRAININGKISS,26,AROMATICMIST,30,WIDEGUARD,36,LANTERNFRUIT,41,STRENGTHSAP,46,MOONBLAST,50,MOONLIGHT',
         tutor_drop=FLYING_ONLY | {'TAILWIND', 'DRAGONDANCE', 'OUTRAGE'},
         tutor_add='CALMMIND,CHARM,DAZZLINGGLEAM,DRAININGKISS,MISTYTERRAIN,MOONBLAST,PLAYROUGH,POLLENPUFF,TRICKROOM,'
                   'LIFEDEW,HEALPULSE',
         egg='CURSE,LEAFBLADE,LEECHSEED,NATUREPOWER,SYNTHESIS,WISH,YAWN,HEALBELL',
         height='2.1', weight='96.0', color='Green', category='Gloamfruit',
         dex="Born in the Gloamwood's endless dusk, its fruit stores what little light falls there and glows all "
             "night. Lost travelers follow the glow home, and Elowen children tie ribbons to its neck in thanks."),
    dict(sp='GOLDEEN', types='WATER,ICE', stats=(45, 72, 62, 33, 50, 58),
         abil='SWIFTSWIM,SLUSHRUSH', hidden='LIGHTNINGROD',
         moves='1,TAILWHIP,1,PECK,5,POWDERSNOW,10,WATERPULSE,15,HORNATTACK,20,ICESHARD,25,AQUARING,30,FLAIL,'
               '35,WATERFALL,40,ICICLECRASH,45,MEGAHORN,50,HORNDRILL',
         tutor_add='ICICLESPEAR,ICESPINNER,AVALANCHE,SNOWSCAPE,ICEFANG,CHILLINGWATER',
         egg='AQUAJET,AQUATAIL,BODYSLAM,HAZE,ICEFANG,MUDSHOT,PSYBEAM,SKITTERSMACK',
         height='0.6', weight='16.0', category='Ice Horn',
         dex="It rams holes in the sea ice to breathe. Isenmar children race them across the frozen harbor, "
             "skating behind on a rope tied to the tail."),
    dict(sp='SEAKING', types='WATER,ICE', stats=(80, 105, 72, 50, 71, 72),
         abil='SWIFTSWIM,SLUSHRUSH', hidden='LIGHTNINGROD',
         moves='0,HARPOONLANCE,1,TAILWHIP,1,POWDERSNOW,1,WATERPULSE,1,PECK,15,HORNATTACK,20,ICESHARD,25,AQUARING,'
               '30,FLAIL,37,WATERFALL,44,ICICLECRASH,51,MEGAHORN,58,HORNDRILL',
         tutor_add='ICICLESPEAR,ICESPINNER,AVALANCHE,SNOWSCAPE,ICEFANG,CHILLINGWATER,LIQUIDATION',
         height='1.3', weight='44.0', category='Harpoon',
         dex="Its horn grows barbed from ramming through sea ice, and once it strikes it does not let go. In "
             "Isenmar a fisher's worth is judged by the Seaking they have ridden."),
    dict(sp='DRIFLOON', types='ELECTRIC,FLYING', stats=(90, 40, 34, 70, 70, 44),
         abil='AFTERMATH,UNBURDEN', hidden='ELECTROMORPHOSIS',
         moves='1,THUNDERSHOCK,1,MINIMIZE,4,GUST,8,CHARGE,12,SHOCKWAVE,16,ELECTROBALL,20,AIRCUTTER,24,STOCKPILE,'
               '24,SPITUP,24,SWALLOW,29,DISCHARGE,32,TAILWIND,36,BATONPASS,40,THUNDERBOLT,44,EXPLOSION',
         tutor_drop={'SHADOWBALL', 'HEX', 'PHANTOMFORCE', 'SHADOWCLAW', 'OMINOUSWIND', 'SPITE', 'CURSE',
                     'NIGHTSHADE', 'SHADOWSNEAK', 'DESTINYBOND', 'POLTERGEIST'},
         tutor_add='THUNDERBOLT,THUNDER,THUNDERWAVE,VOLTSWITCH,ELECTROBALL,CHARGEBEAM,ELECTRICTERRAIN,DISCHARGE,'
                   'RISINGVOLTAGE,EERIEIMPULSE,AIRCUTTER,AIRSLASH,HURRICANE',
         egg='CLEARSMOG,DEFOG,HAZE,MEMENTO,TAILWIND,WEATHERBALL,ELECTRIFY',
         height='0.4', weight='1.0', category='Spark Balloon',
         dex="It drifts up the cliffs of the City Above on warm air, crackling. A child who holds its string "
             "gets a static shock, but never floats away."),
    dict(sp='DRIFBLIM', types='ELECTRIC,FLYING', stats=(130, 50, 60, 100, 70, 88),
         abil='AFTERMATH,UNBURDEN', hidden='ELECTROMORPHOSIS',
         moves='0,SKYLANTERN,1,STRENGTHSAP,1,GUST,1,MINIMIZE,1,THUNDERSHOCK,1,CHARGE,12,SHOCKWAVE,16,ELECTROBALL,'
               '20,AIRCUTTER,24,STOCKPILE,24,SPITUP,24,SWALLOW,31,DISCHARGE,36,TAILWIND,42,BATONPASS,48,THUNDERBOLT,'
               '54,EXPLOSION',
         tutor_drop={'SHADOWBALL', 'HEX', 'PHANTOMFORCE', 'SHADOWCLAW', 'OMINOUSWIND', 'SPITE', 'CURSE',
                     'NIGHTSHADE', 'SHADOWSNEAK', 'DESTINYBOND', 'POLTERGEIST'},
         tutor_add='THUNDERBOLT,THUNDER,THUNDERWAVE,VOLTSWITCH,ELECTROBALL,CHARGEBEAM,ELECTRICTERRAIN,DISCHARGE,'
                   'RISINGVOLTAGE,EERIEIMPULSE,AIRCUTTER,AIRSLASH,HURRICANE',
         height='1.2', weight='14.0', category='Sky Lantern',
         dex="Lumen's lamplighters release them at dusk. They hang over the City Above all night, glowing with "
             "stored lightning, and are reeled back in at dawn."),
    dict(sp='TRAPINCH', types='FIRE', stats=(45, 100, 45, 45, 45, 10),
         abil='HYPERCUTTER,ARENATRAP', hidden='SHEERFORCE',
         moves='1,ASTONISH,1,EMBER,8,BITE,12,FIRESPIN,16,INCINERATE,20,BULLDOZE,24,DIG,28,CRUNCH,32,SUNNYDAY,'
               '36,FIREFANG,40,EARTHQUAKE,44,SUPERPOWER,48,FISSURE',
         tutor_add='FLAMETHROWER,FIREBLAST,FLAMECHARGE,FIREFANG,WILLOWISP,HEATWAVE,OVERHEAT,TEMPERFLARE',
         egg='BUGBITE,ENDURE,FLAIL,FIRELASH,GUST,MUDSHOT,QUICKATTACK,SIGNALBEAM',
         height='0.7', weight='16.0', category='Ash Pit',
         dex="It digs its funnel in warm ash on the caldera's rim. Anything that slides in lands on embers, "
             "and its jaws are waiting."),
    dict(sp='VIBRAVA', types='FIRE,DRAGON', stats=(50, 70, 50, 50, 50, 70),
         abil='LEVITATE', hidden=None,
         moves='-1,SUPERSONIC,-1,FISSURE,-1,CRUNCH,-1,SUPERPOWER,-1,ASTONISH,-1,BULLDOZE,0,DRAGONBREATH,1,BITE,'
               '1,DIG,1,EMBER,12,FIRESPIN,16,INCINERATE,20,DRAGONTAIL,24,SCREECH,28,BUGBUZZ,32,SUNNYDAY,'
               '38,CINDERSONG,44,FLAMETHROWER,50,UPROAR,56,DRAGONRUSH,62,BOOMBURST',
         tutor_add='FLAMETHROWER,FIREBLAST,FLAMECHARGE,FIREFANG,WILLOWISP,HEATWAVE,OVERHEAT,TEMPERFLARE',
         height='1.1', weight='15.5', category='Ember Hum',
         dex="Its wings can't lift it far yet. It beats them to fan the coals of Ashkaar's forges, and smiths "
             "pay for the low hum it makes."),
    dict(sp='FLYGON', types='FIRE,DRAGON', stats=(80, 90, 75, 105, 70, 100),
         abil='LEVITATE', hidden=None,
         moves='-1,BITE,-1,FISSURE,-1,DIG,-1,CRUNCH,-1,SUPERPOWER,-1,ASTONISH,-1,DRAGONDANCE,-1,FEINT,'
               '0,DRAGONCLAW,1,EMBER,1,SUPERSONIC,1,DRAGONBREATH,1,BULLDOZE,12,FIRESPIN,16,INCINERATE,20,DRAGONTAIL,'
               '24,SCREECH,28,BUGBUZZ,32,SUNNYDAY,38,CINDERSONG,44,FLAMETHROWER,52,DRAGONPULSE,60,OVERHEAT,68,BOOMBURST',
         tutor_add='FLAMETHROWER,FIREBLAST,FLAMECHARGE,FIREFANG,WILLOWISP,HEATWAVE,OVERHEAT,TEMPERFLARE,'
                   'SCORCHINGSANDS,DRACOMETEOR',
         height='2.0', weight='84.0', category='Cinderwing',
         dex="Ashkaar's legions ride them over the caldera. The cinder veil their wings hum into being is how "
             "a scout tells a friendly rider from a raider."),
    dict(sp='LEDYBA', types='BUG,FIGHTING', stats=(45, 50, 35, 25, 55, 55),
         abil='IRONFIST,EARLYBIRD', hidden='SCRAPPY',
         moves='1,TACKLE,1,FOCUSENERGY,5,MACHPUNCH,8,ROCKSMASH,12,REFLECT,12,LIGHTSCREEN,12,SAFEGUARD,15,BUGBITE,'
               '19,DETECT,22,FLURRYJAB,26,BATONPASS,29,AGILITY,33,DRAINPUNCH,36,LUNGE,40,CLOSECOMBAT',
         tutor_drop=FLYING_ONLY,
         tutor_add='BULKUP,BRICKBREAK,DRAINPUNCH,ICEPUNCH,THUNDERPUNCH,FIREPUNCH,POWERUPPUNCH,FOCUSPUNCH,LOWKICK,'
                   'CLOSECOMBAT,UTURN,COACHING,AURASPHERE',
         egg='BUGBITE,COUNTER,DIZZYPUNCH,FEINT,MACHPUNCH,POWERUPPUNCH,VACUUMWAVE,BULLETPUNCH',
         height='0.9', weight='11.5', category='Shadowbox',
         dex="Its spots faded long ago in Nadir's lightless mines. The colonies that came back up still box "
             "their own shadows for hours, four fists blurring."),
    dict(sp='LEDIAN', types='BUG,FIGHTING', stats=(60, 95, 60, 30, 60, 85),
         abil='IRONFIST,EARLYBIRD', hidden='SCRAPPY',
         moves='0,FLURRYJAB,1,TACKLE,1,FOCUSENERGY,1,MACHPUNCH,1,ROCKSMASH,12,REFLECT,12,LIGHTSCREEN,12,SAFEGUARD,'
               '15,BUGBITE,20,DETECT,24,BULKUP,29,BATONPASS,33,AGILITY,38,DRAINPUNCH,42,LUNGE,47,CLOSECOMBAT',
         tutor_drop=FLYING_ONLY,
         tutor_add='BULKUP,BRICKBREAK,DRAINPUNCH,ICEPUNCH,THUNDERPUNCH,FIREPUNCH,POWERUPPUNCH,FOCUSPUNCH,LOWKICK,'
                   'CLOSECOMBAT,UTURN,COACHING,AURASPHERE',
         height='1.4', weight='38.0', category='Pit Brawler',
         dex="The crowds at the Pit swear they hear one blow when it lands four. The pale stars on its shell are "
             "scars, one for every bout it has won."),
    dict(sp='BRONZOR', types='GHOST,PSYCHIC', stats=(57, 20, 76, 40, 84, 23),
         abil='LEVITATE', hidden='CURSEDBODY',
         moves='1,CONFUSION,1,ASTONISH,4,CONFUSERAY,8,DISABLE,12,IMPRISON,16,HEX,20,HYPNOSIS,24,SAFEGUARD,'
               '28,EXTRASENSORY,32,SHADOWBALL,36,CALMMIND,40,TRICKROOM,44,FUTURESIGHT',
         tutor_drop=STEEL_ONLY,
         tutor_add='SHADOWBALL,HEX,WILLOWISP,NIGHTSHADE,SHADOWSNEAK,CONFUSERAY,PAINSPLIT,SPITE,CALMMIND',
         height='0.5', weight='42.0', category='Mirror',
         dex="Its back is a cold black mirror. In Antumbra it hangs above doorways, and whoever touches it sees, "
             "for an instant, the face of someone they have lost."),
    dict(sp='BRONZONG', types='GHOST,PSYCHIC', stats=(80, 50, 95, 115, 115, 45),
         abil='LEVITATE', hidden='CURSEDBODY',
         moves='0,KNELL,1,CONFUSION,1,ASTONISH,1,CONFUSERAY,1,DISABLE,1,WEATHERBALL,1,BLOCK,12,IMPRISON,16,HEX,'
               '20,HYPNOSIS,24,SAFEGUARD,28,EXTRASENSORY,32,SHADOWBALL,38,CALMMIND,44,PERISHSONG,50,FUTURESIGHT,'
               '56,TRICKROOM',
         tutor_drop=STEEL_ONLY,
         tutor_add='SHADOWBALL,HEX,WILLOWISP,NIGHTSHADE,SHADOWSNEAK,CONFUSERAY,PAINSPLIT,SPITE,CALMMIND',
         height='1.3', weight='120.0', category='Mourning Bell',
         dex="Antumbra's chapels rang it once for every soul the glass took. Now it rings by itself, and the "
             "mourners know what it means before the news comes."),
    # ---- wave 2 -------------------------------------------------------------------------------------------
    dict(sp='BALTOY', types='ROCK,GHOST', stats=(40, 60, 60, 25, 60, 55),
         abil='LEVITATE', hidden='MUMMY',
         moves='1,HARDEN,1,ASTONISH,3,ROCKTHROW,6,RAPIDSPIN,9,MUDSLAP,12,ROCKTOMB,15,SHADOWSNEAK,18,ANCIENTPOWER,'
               '21,HEX,24,SANDTOMB,27,STEALTHROCK,30,SHADOWCLAW,33,ROCKSLIDE,39,CURSE,45,SANDSTORM',
         tutor_add='SHADOWCLAW,SHADOWSNEAK,PHANTOMFORCE,POLTERGEIST,ROCKSLIDE,STONEEDGE,ROCKBLAST,STEALTHROCK,'
                   'CURSE,SPITE,WILLOWISP,PAINSPLIT,HEX',
         height='0.5', weight='21.5', color='Brown', category='Tomb Idol',
         dex="Ossaria buried a clay Baltoy with every Elector to guard the tomb. When the Bleed came they woke, "
             "and they still spin through the ossuaries at night, counting the dead."),
    dict(sp='CLAYDOL', types='ROCK,GHOST', stats=(60, 100, 100, 45, 110, 85),
         abil='LEVITATE', hidden='MUMMY',
         moves='0,TOMBSTONE,1,HARDEN,1,ASTONISH,1,ROCKTHROW,1,RAPIDSPIN,9,MUDSLAP,12,ROCKTOMB,15,SHADOWSNEAK,'
               '18,ANCIENTPOWER,21,HEX,24,SANDTOMB,27,STEALTHROCK,30,SHADOWCLAW,33,ROCKSLIDE,40,CURSE,46,STONEEDGE,'
               '52,EARTHQUAKE,58,POLTERGEIST',
         tutor_add='SHADOWCLAW,SHADOWSNEAK,PHANTOMFORCE,POLTERGEIST,ROCKSLIDE,STONEEDGE,ROCKBLAST,STEALTHROCK,'
                   'CURSE,SPITE,WILLOWISP,PAINSPLIT,HEX,HEAVYSLAM,BODYPRESS',
         height='1.5', weight='108.0', color='Brown', category='Tomb Warden',
         dex="Its eyes are painted on, and they open only for grave robbers. The Mural Gallery's curators leave a "
             "Claydol standing at the frieze every night and find the floor swept clean by morning."),
    dict(sp='MURKROW', types='STEEL,DARK', stats=(60, 90, 60, 50, 55, 90),
         abil='INSOMNIA,SUPERLUCK', hidden='PRANKSTER',
         moves='1,PECK,1,ASTONISH,5,METALCLAW,11,HAZE,15,NIGHTSHADE,21,ASSURANCE,25,TAUNT,31,IRONDEFENSE,'
               '35,SUCKERPUNCH,41,NIGHTSLASH,45,TORMENT,50,IRONHEAD,55,FOULPLAY',
         tutor_add='IRONHEAD,METALCLAW,IRONDEFENSE,STEELWING,FLASHCANNON,KNOCKOFF,THROATCHOP,PARTINGSHOT',
         height='0.5', weight='8.5', color='Gray', category='Gilt Crow',
         dex="Three centuries of gilt dust from the Basilica's crown-spire have plated its feathers. Crownhaven "
             "says the Crown stands as long as the crows roost on it."),
    dict(sp='HONCHKROW', types='STEEL,DARK', stats=(100, 125, 80, 60, 70, 70),
         abil='INSOMNIA,SUPERLUCK', hidden='MOXIE',
         moves='0,IRONVERDICT,1,PECK,1,ASTONISH,1,METALCLAW,1,HAZE,1,NIGHTSHADE,1,ASSURANCE,1,TAUNT,1,SUCKERPUNCH,'
               '1,NIGHTSLASH,1,TORMENT,45,IRONDEFENSE,55,SWORDSDANCE,65,IRONHEAD,75,FOULPLAY',
         tutor_add='IRONHEAD,METALCLAW,IRONDEFENSE,STEELWING,FLASHCANNON,KNOCKOFF,THROATCHOP,PARTINGSHOT,'
                   'SWORDSDANCE,HEAVYSLAM',
         height='0.9', weight='51.0', color='Gray', category='Ravenmaster',
         dex="The Crown's ravenmaster. It never strikes first: it waits for the accused to speak, then answers "
             "with an iron beak. The palace guard salute it in the halls."),
    dict(sp='KRICKETOT', types='BUG,STEEL', stats=(37, 25, 51, 25, 41, 15),
         abil='SHEDSKIN', hidden='PUNKROCK',
         moves='1,GROWL,1,BIDE,6,STRUGGLEBUG,16,BUGBITE',
         tutor_add='METALSOUND,SNORE,ECHOEDVOICE',
         height='0.3', weight='4.0', color='Yellow', category='Chime',
         dex="Its antennae ring when they touch like tiny brass bells. Elowen children carry one in a jar to "
             "practice their singing, and it rings back the right note."),
    dict(sp='KRICKETUNE', types='BUG,STEEL', stats=(77, 50, 71, 85, 61, 40),
         abil='PUNKROCK,SWARM', hidden='TECHNICIAN',
         moves='1,GROWL,1,BIDE,1,STRUGGLEBUG,1,METALSOUND,14,SING,18,MIRRORSHOT,22,ECHOEDVOICE,26,VESPERTOLL,'
               '30,SCREECH,34,BUGBUZZ,38,QUIVERDANCE,44,PERISHSONG',
         tutor_add='METALSOUND,FLASHCANNON,BUGBUZZ,ECHOEDVOICE,HYPERVOICE,SNARL,SIGNALBEAM,STEELBEAM,'
                   'DAZZLINGGLEAM,SING,PERISHSONG',
         height='1.0', weight='26.0', color='Yellow', category='Bellwing',
         dex="Crownhaven's choirmasters took them from the Elowen meadows to the Basilica belfries, and in "
             "three hundred years their wings tuned themselves to the bells. They sing Vespers with the choir."),
    # ---- wave 3 (2026-12-14): lines whose strongest form is band D, one per kingdom it suits ---------------------
    dict(sp='BARBOACH', types='WATER,ELECTRIC', stats=(50, 38, 43, 58, 41, 58),
         abil='HYDRATION,STATIC', hidden='MOTORDRIVE',
         moves='1,WATERGUN,1,THUNDERSHOCK,6,MUDSLAP,9,AMNESIA,12,WATERPULSE,15,CHARGE,18,REST,18,SNORE,'
               '21,SHOCKWAVE,24,MUDDYWATER,27,DISCHARGE,31,SILTSHOCK,36,AQUARING,41,THUNDERBOLT,46,HYDROPUMP',
         tutor_add='THUNDERBOLT,THUNDER,THUNDERWAVE,VOLTSWITCH,CHARGEBEAM,DISCHARGE,ELECTRICTERRAIN,RISINGVOLTAGE,'
                   'EERIEIMPULSE,SCALD',
         egg='AQUATAIL,FLAIL,HYDROPUMP,MUDSHOT,SPARK,THRASH,WHIRLPOOL,MAGNETRISE',
         height='0.4', weight='2.2', color='Yellow', category='Spark Whisker',
         dex="It lives in the Sluiceworks' spillways, where the water carries a charge. Its whiskers crackle in "
             "the silt, and the stall-keepers of Lumen keep one in a bowl to tell them when a storm is coming."),
    dict(sp='WHISCASH', types='WATER,ELECTRIC', stats=(110, 58, 73, 96, 71, 60),
         abil='HYDRATION,STATIC', hidden='MOTORDRIVE',
         moves='0,SILTSHOCK,1,WATERGUN,1,THUNDERSHOCK,1,MUDSLAP,1,AMNESIA,1,WATERPULSE,15,CHARGE,18,REST,18,SNORE,'
               '21,SHOCKWAVE,24,MUDDYWATER,28,DISCHARGE,34,AQUARING,40,THUNDERBOLT,46,HYDROPUMP,52,ZAPCANNON',
         tutor_add='THUNDERBOLT,THUNDER,THUNDERWAVE,VOLTSWITCH,CHARGEBEAM,DISCHARGE,ELECTRICTERRAIN,RISINGVOLTAGE,'
                   'EERIEIMPULSE,SCALD',
         height='0.9', weight='23.6', color='Yellow', category='Stormwhisker',
         dex="It sleeps in the turbine pools of the Sluiceworks and wakes when the current changes. Zenith's "
             "engineers swear it felt the Shatter coming an hour before the lamps did."),
    dict(sp='HOOTHOOT', types='DARK,PSYCHIC', stats=(60, 30, 30, 50, 52, 40),
         abil='INSOMNIA,FOREWARN', hidden='TINTEDLENS',
         moves='1,TACKLE,1,GROWL,3,HYPNOSIS,6,CONFUSION,9,ECHOEDVOICE,12,SNARL,15,REFLECT,18,NIGHTSHADE,'
               '21,PSYBEAM,24,ASSURANCE,27,EXTRASENSORY,30,CALMMIND,33,DREAMEATER,36,NIGHTDAZE',
         tutor_drop=FLYING_ONLY,
         tutor_add='DARKPULSE,SNARL,NASTYPLOT,FOULPLAY,KNOCKOFF,PSYCHIC,PSYSHOCK,CALMMIND,TRICKROOM,THIEF',
         egg='FEATHERDANCE,HAZE,MIRRORMOVE,NIGHTSHADE,SUPERSONIC,WHIRLWIND,PURSUIT,FORESIGHT',
         height='0.7', weight='21.0', color='Black', category='Night Watch',
         dex="It stands on one leg on Antumbra's lamp posts and counts the hours of the long night aloud. It has "
             "never once missed one, and it has never once been asked to."),
    dict(sp='NOCTOWL', types='DARK,PSYCHIC', stats=(100, 40, 60, 106, 86, 60),
         abil='INSOMNIA,FOREWARN', hidden='TINTEDLENS',
         moves='0,OWLSVIGIL,1,TACKLE,1,GROWL,1,HYPNOSIS,1,CONFUSION,1,ECHOEDVOICE,12,SNARL,15,REFLECT,18,NIGHTSHADE,'
               '23,PSYBEAM,28,ASSURANCE,33,EXTRASENSORY,38,CALMMIND,43,DREAMEATER,48,NIGHTDAZE,53,NASTYPLOT',
         tutor_drop=FLYING_ONLY,
         tutor_add='DARKPULSE,SNARL,NASTYPLOT,FOULPLAY,KNOCKOFF,PSYCHIC,PSYSHOCK,CALMMIND,TRICKROOM,THIEF',
         height='1.6', weight='40.8', color='Black', category='Vigil',
         dex="The Fixed of Antumbra stand in glass in the squares, and a Noctowl keeps vigil over each of them. "
             "Their families say it is watching for the moment they move again."),
    # Sunkern stays pure Grass: it's wild on Thistledown Lea before Tamsin, and a Fire type there would answer her
    # Bugs (Revision 16). The Sun Stone makes it Grass/Fire, and that comes after Rook.
    dict(sp='SUNKERN', types='GRASS', stats=(30, 30, 30, 40, 30, 20),
         abil='FLASHFIRE,SOLARPOWER', hidden='EARLYBIRD',
         moves='1,ABSORB,1,GROWTH,4,EMBER,7,MEGADRAIN,10,INGRAIN,13,INCINERATE,16,LEECHSEED,19,GIGADRAIN,'
               '22,SUNNYDAY,25,ENDEAVOR,28,SEEDBOMB,31,CINDERBLOOM,34,SOLARBEAM,37,FLAMETHROWER',
         tutor_add='FLAMETHROWER,FIREBLAST,WILLOWISP,HEATWAVE,OVERHEAT,FLAMECHARGE,MYSTICALFIRE,SCORCHINGSANDS,'
                   'WEATHERBALL',
         egg='BIDE,CURSE,GRASSWHISTLE,HELPINGHAND,NATUREPOWER,MORNINGSUN,FLAMEBURST,HEATWAVE',
         height='0.3', weight='1.8', color='Red', category='Ember Seed',
         dex="It falls from the caldera rim with the ash and lies warm in the cinders until something steps on "
             "it. Ashkaar children carry one in a pocket through the winter."),
    dict(sp='SUNFLORA', types='GRASS,FIRE', stats=(75, 55, 65, 115, 85, 30),
         abil='FLASHFIRE,SOLARPOWER', hidden='EARLYBIRD',
         moves='0,CINDERBLOOM,1,ABSORB,1,GROWTH,1,EMBER,1,POUND,1,FLOWERSHIELD,4,RAZORLEAF,7,MEGADRAIN,10,INGRAIN,'
               '13,INCINERATE,16,LEECHSEED,19,GIGADRAIN,22,SUNNYDAY,25,PETALDANCE,28,LAVAPLUME,31,PETALBLIZZARD,'
               '34,SOLARBEAM,38,FLAMETHROWER,43,LEAFSTORM,48,FIREBLAST',
         tutor_add='FLAMETHROWER,FIREBLAST,WILLOWISP,HEATWAVE,OVERHEAT,FLAMECHARGE,MYSTICALFIRE,SCORCHINGSANDS,'
                   'WEATHERBALL',
         height='0.9', weight='9.0', color='Red', category='Cinderbloom',
         dex="It grows only where the Cinderhorn's ash has fallen, and turns its face to the caldera, not the sun. "
             "The legions plant a row of them along the war roads to light the way home."),
    dict(sp='DUCKLETT', types='ICE,FAIRY', stats=(62, 40, 50, 50, 55, 48),
         abil='ICEBODY,BIGPECKS', hidden='PASTELVEIL',
         moves='1,POWDERSNOW,3,FAIRYWIND,6,DEFOG,9,ICESHARD,13,DISARMINGVOICE,15,AURORABEAM,19,FEATHERDANCE,'
               '21,DRAININGKISS,24,MIST,30,ICEBEAM,34,FROSTWALTZ',
         tutor_add='ICEBEAM,BLIZZARD,ICYWIND,FREEZEDRY,SNOWSCAPE,HAZE,DAZZLINGGLEAM,MOONBLAST,PLAYROUGH,'
                   'MISTYTERRAIN,DRAININGKISS',
         egg='AQUAJET,AQUARING,BRINE,GUST,LUCKYCHANT,MIRRORMOVE,STEELWING,HAZE',
         height='0.5', weight='5.5', color='White', category='Snow Duck',
         dex="Ducklings skate on the frozen lake by Rimeholt in long wobbling lines. The Holdfast's guards are "
             "forbidden to laugh at them on duty, and fail every winter."),
    dict(sp='SWANNA', types='ICE,FAIRY', stats=(75, 57, 63, 105, 85, 88),
         abil='ICEBODY,BIGPECKS', hidden='PASTELVEIL',
         moves='0,FROSTWALTZ,1,POWDERSNOW,1,FAIRYWIND,1,DEFOG,1,ICESHARD,13,DISARMINGVOICE,15,AURORABEAM,'
               '19,FEATHERDANCE,21,DRAININGKISS,24,MIST,30,ICEBEAM,37,MOONBLAST,42,CALMMIND,47,BLIZZARD',
         tutor_add='ICEBEAM,BLIZZARD,ICYWIND,FREEZEDRY,SNOWSCAPE,HAZE,DAZZLINGGLEAM,MOONBLAST,PLAYROUGH,'
                   'MISTYTERRAIN,DRAININGKISS',
         height='1.3', weight='24.2', color='White', category='Frost Swan',
         dex="At the first freeze they dance on Rimeholt's lake until the ice is thick enough to hold the town. "
             "The Thane does not open the winter roads until the swans have danced."),
    dict(sp='WOOBAT', types='POISON,PSYCHIC', stats=(65, 40, 48, 60, 43, 67),
         abil='UNAWARE,STENCH', hidden='SIMPLE',
         moves='1,CONFUSION,1,ATTRACT,5,POISONGAS,10,AMNESIA,15,ACIDSPRAY,20,HEARTSTAMP,25,VENOSHOCK,30,CALMMIND,'
               '35,PSYCHIC,41,SLUDGEBOMB,47,FUTURESIGHT',
         tutor_add='SLUDGEBOMB,SLUDGEWAVE,VENOSHOCK,TOXIC,ACIDSPRAY,CLEARSMOG,TOXICSPIKES,CALMMIND',
         egg='CHARM,DEFOG,FLATTER,KNOCKOFF,PLUCK,SUPERSONIC,SYNCHRONOISE,CLEARSMOG',
         height='0.4', weight='2.1', color='Purple', category='Miasma Bat',
         dex="It roosts where the mine air is worst and breathes it in. The Nadir miners say that while the Woobat "
             "are still hanging from the beams, the air below is safe enough."),
    dict(sp='SWOOBAT', types='POISON,PSYCHIC', stats=(75, 57, 63, 87, 63, 80),
         abil='UNAWARE,STENCH', hidden='SIMPLE',
         moves='0,MIASMANOTE,1,CONFUSION,1,ATTRACT,1,POISONGAS,1,AMNESIA,15,ACIDSPRAY,20,HEARTSTAMP,25,VENOSHOCK,'
               '30,CALMMIND,35,PSYCHIC,41,SLUDGEBOMB,47,FUTURESIGHT,53,TOXIC',
         tutor_add='SLUDGEBOMB,SLUDGEWAVE,VENOSHOCK,TOXIC,ACIDSPRAY,CLEARSMOG,TOXICSPIKES,CALMMIND',
         height='0.9', weight='10.5', color='Purple', category='Miasma Bat',
         dex="It hums one low note into the deep shafts, and the bad air settles to the floor. A Nadir crew that "
             "has a Swoobat with it is a crew that comes home."),
]


def fail(msg):
    print('ERROR', msg)
    sys.exit(1)


def move_list(s, where):
    toks = s.split(',')
    if len(toks) % 2:
        fail(f'{where}: odd move list')
    for lvl, mv in zip(toks[0::2], toks[1::2]):
        int(lvl)
        if mv not in MOVES:
            fail(f'{where}: unknown move {mv}')
    return s


def ids(s, pool, where):
    out = [x for x in s.split(',') if x]
    for x in out:
        if x not in pool:
            fail(f'{where}: unknown {x}')
    return out


lines = ['# See design/VELMORA_FORMS.md. Generated by tools/gen_velmora_forms.py: edit the spec there, not this file.',
         '#-------------------------------']
for f in FORMS:
    sp = f['sp']
    base = SPECIES.get(sp) or fail(f'no species {sp}')
    if f'{sp},1' in TAKEN:
        fail(f'{sp}: form 1 already exists in the base PBS (a Mega or a regional form)')
    bh, ba, bd, bs, bsa, bsd = [int(x) for x in base['BaseStats'].split(',')]
    hp, at, de, sa, sd, spe = f['stats']
    if hp + at + de + sa + sd + spe != bh + ba + bd + bs + bsa + bsd:
        fail(f'{sp}: BST {hp + at + de + sa + sd + spe} != base {bh + ba + bd + bs + bsa + bsd}')
    tutor = [t for t in base.get('TutorMoves', '').split(',') if t and t not in f.get('tutor_drop', set())]
    for t in f.get('tutor_add', '').split(','):
        if t and t not in tutor:
            tutor.append(t)
    ids(','.join(tutor), MOVES, sp + ' tutor')
    for t in f['types'].split(','):
        if t not in {'NORMAL', 'FIRE', 'WATER', 'GRASS', 'ELECTRIC', 'ICE', 'FIGHTING', 'POISON', 'GROUND', 'FLYING',
                     'PSYCHIC', 'BUG', 'ROCK', 'GHOST', 'DRAGON', 'DARK', 'STEEL', 'FAIRY'}:
            fail(f'{sp}: type {t}')
    ids(f['abil'], ABILS, sp + ' abilities')
    lines.append(f'[{sp},1]')
    lines.append('FormName = Velmoran')
    lines.append(f"Types = {f['types']}")
    lines.append(f'BaseStats = {hp},{at},{de},{spe},{sa},{sd}')
    lines.append(f"Abilities = {f['abil']}")
    if f.get('hidden'):
        ids(f['hidden'], ABILS, sp + ' hidden')
        lines.append(f"HiddenAbilities = {f['hidden']}")
    lines.append('Moves = ' + move_list(f['moves'], sp))
    lines.append('TutorMoves = ' + ','.join(sorted(tutor)))
    if f.get('egg'):
        ids(f['egg'], MOVES, sp + ' egg')
        lines.append(f"EggMoves = {f['egg']}")
    lines.append(f"Height = {f['height']}")
    lines.append(f"Weight = {f['weight']}")
    if f.get('color'):
        lines.append(f"Color = {f['color']}")
    lines.append(f"Category = {f['category']}")
    lines.append(f"Pokedex = {f['dex']}")
    lines.append('Generation = 9')
    lines.append('#-------------------------------')
    print(f"{sp:10s} {f['types']:16s} BST {hp + at + de + sa + sd + spe}  tutor {len(tutor)}")

open(os.path.join(OUT, 'pokemon_forms_velmora.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
ml = ['# Velmoran forms\' signature moves (design/VELMORA_FORMS.md). Existing function codes only.',
      '#-------------------------------']
for m in NEW_MOVES:
    ml.append(f"[{m['id']}]")
    for k in ('Name', 'Type', 'Category', 'Power', 'Accuracy', 'TotalPP', 'Target', 'FunctionCode', 'Flags',
              'EffectChance', 'Description'):
        if k in m:
            ml.append(f'{k} = {m[k]}')
    ml.append('#-------------------------------')
open(os.path.join(OUT, 'moves_velmora.txt'), 'w', encoding='utf-8').write('\n'.join(ml) + '\n')
al = ['# Velmoran forms\' abilities (design/VELMORA_FORMS.md); effects in Prismfall Core/048_VelmoraForms.rb.',
      '#-------------------------------']
for a in NEW_ABILITIES:
    al += [f"[{a['id']}]", f"Name = {a['Name']}", f"Description = {a['Description']}", '#-------------------------------']
open(os.path.join(OUT, 'abilities_velmora.txt'), 'w', encoding='utf-8').write('\n'.join(al) + '\n')
print('wrote 3 files')
