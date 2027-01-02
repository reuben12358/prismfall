# RETIRED 2026-12-09. pbs/trainers.txt IS THE SOURCE NOW; edit it directly and run tools/validate_trainers.py.
#
# The 2026-12-07 story reboot (new gym order, level caps 20..90, six-Pokemon teams, new rival and boss teams) was
# written straight into pbs/trainers.txt. Nothing below was updated: this file still produces the game as it was
# before (Kaito at Lv 41-43 as Gym 8, Dorian at Lv 9-14 as Gym 1). Redirecting its output into pbs/trainers.txt
# would undo the reboot, so it refuses to run without --pre-reboot. It is kept for the rules it encodes
# (Hard +100 / Casual +200 derivation, the Mega rule, the EV templates) and for a comparison with the old game:
#     python3 -I gen.py --pre-reboot cameos.py > /tmp/old_trainers.txt
#
# Was: Prismfall trainers.txt generator. Each team is written once (Standard); Hard (+100) and Casual (+200) are derived.
import sys

if "--pre-reboot" not in sys.argv:
    sys.stderr.write("gen.py is retired: it generates the pre-reboot trainers and would overwrite the 2026-12-07 reboot.\n"
                     "pbs/trainers.txt is the source now. For the old teams, to compare: python3 -I gen.py --pre-reboot [cameos.py]\n")
    sys.exit(2)
sys.argv.remove("--pre-reboot")

EV = {  # PBS order: HP, Atk, Def, Spe, SpA, SpD
    "A": "4,252,0,252,0,0", "S": "4,0,0,252,252,0", "BA": "252,252,4,0,0,0",
    "BS": "252,0,4,0,252,0", "PD": "252,0,252,0,0,4", "SD": "252,0,4,0,0,252",
    "HA": "252,252,0,0,0,4", "HS": "252,0,0,4,252,0", "MX": "0,128,0,252,128,0",
    "BPD": "252,4,252,0,0,0", "SPD": "252,0,0,4,0,252",
}
TR_IV = "31,31,31,0,31,31"
MEGA_STONES = {"VENUSAURITE", "CHARIZARDITEX", "CHARIZARDITEY", "BLASTOISINITE", "BEEDRILLITE", "PIDGEOTITE", "ALAKAZITE",
               "SLOWBRONITE", "GENGARITE", "KANGASKHANITE", "PINSIRITE", "GYARADOSITE", "AERODACTYLITE", "AMPHAROSITE",
               "STEELIXITE", "SCIZORITE", "HERACRONITE", "HOUNDOOMINITE", "TYRANITARITE", "SCEPTILITE", "BLAZIKENITE",
               "SWAMPERTITE", "GARDEVOIRITE", "SABLENITE", "MAWILITE", "AGGRONITE", "MEDICHAMITE", "MANECTITE", "SHARPEDONITE",
               "CAMERUPTITE", "ALTARIANITE", "BANETTITE", "ABSOLITE", "GLALITITE", "SALAMENCITE", "METAGROSSITE", "LATIASITE",
               "LATIOSITE", "LOPUNNITE", "GARCHOMPITE", "LUCARIONITE", "ABOMASITE", "GALLADITE", "AUDINITE", "DIANCITE",
               "MEWTWONITEX", "MEWTWONITEY"}
# SPINE Revision 21 (plugins/Prismfall Mega 001: MEGA_FULL_LEVEL, WEAK_STONES; design/MEGA_EVOLUTION.md 6):
# a fight whose level cap is MEGA_FROM or more Megas on every difficulty; below it only a Pokemon marked mega_low=True
# with a WEAK stone Megas, on Standard and Hard. A P(..., mega="STONE") Pokemon holds the stone whenever its trainer
# Megas (mega_set / mega_hard / mega_casual replace fields then); mega_modes=(...) overrides the modes.
MEGA_FROM = 50
WEAK_MEGA = {"CAMERUPTITE", "GLALITITE", "ABOMASITE", "BANETTITE", "AUDINITE", "STEELIXITE", "PIDGEOTITE", "BEEDRILLITE",
             "SABLENITE", "AMPHAROSITE", "MANECTITE", "HOUNDOOMINITE", "ABSOLITE", "SHARPEDONITE"}

def mega_modes(o, cap):
    if o.get("mega_modes") is not None:
        return o["mega_modes"]
    if cap >= MEGA_FROM:
        return (0, 1, 2)
    if o.get("mega_low") and o["mega"] in WEAK_MEGA:
        return (0, 1)
    return ()

def P(sp, lv, ab, item, nat, moves, ev="A", only=None, hard=None, casual=None, **kw):
    d = dict(sp=sp, lv=lv, ab=ab, item=item, nat=nat, moves=moves, ev=ev, only=only,
             hard=hard or {}, casual=casual or {})
    d.update(kw)
    return d

def std_iv(top):
    return 12 if top <= 23 else 18 if top <= 35 else 24 if top <= 51 else 28 if top <= 71 else 31

def hard_iv(top):
    """Hard: Standard's IV + 8 up to cap 35, perfect from cap 39 on (Reborn's gym leaders carry IV 10-31 by gym 4; flat 31
    at Lv 11-23 beat even a prepared, capped team 59/60 in the harness)."""
    return 20 if top <= 23 else 26 if top <= 35 else 31

def casual_iv(top):
    return 4 if top <= 23 else 8 if top <= 35 else 12 if top <= 51 else 16 if top <= 71 else 20

def casual_drop(top):
    return 2 if top < 40 else 3 if top < 70 else 4

# Round 4 (BALANCE.md 1, 9): Casual's important fights from cap 40 drop one more level (two from cap 80, three at the
# Festival, 90+) and never hold a Life Orb or a
# Choice item (a typical team won only 60-75% of Casual Gyms 11-16). Brann is left exactly as designed (SPINE Rev 21).
CASUAL_SOFT_TYPES = ("LEADER_", "RIVAL_", "CHAMPION_", "MERIDIAN_", "HOLLOW_", "ARCHSEER_", "ECHO_", "GILDED_")
CASUAL_HARD_ITEMS = ("LIFEORB", "CHOICESPECS", "CHOICEBAND", "CHOICESCARF")
def casual_soft(ttype):
    return ttype.startswith(CASUAL_SOFT_TYPES) and ttype != "LEADER_BRANN"

def hard_ev(spread, level):
    """Hard's 252/252 spreads grow with the journey: at most 6 x level per stat (66 at Lv 11, 114 at 19, full from 42).
    Reference: Reborn and Rejuvenation give trainers min(85, 1.5 x level) by default; 252s everywhere is Reborn's
    Pulse-2 password, not its base game. Harness: flat 252s at Lv 11-15 beat even a prepared Gym 1 team 60/60."""
    top = min(252, 6 * level)
    return ",".join(str(min(int(v), top)) for v in spread.split(","))

def std_ev(spread, cap):
    """Smooth Standard EV ramp post-Act-1: 0 in Act I (<=40), 128/128 (41-48), 180/180 (49-52), full 252/252 (56+)."""
    if cap <= 40:
        return None
    top = 128 if cap <= 48 else 180 if cap <= 52 else 252
    return ",".join(str(min(int(v), top)) for v in spread.split(","))

def bag(top, diff, boss=False):
    if top <= 15:   t = (["POTION"], ["SUPERPOTION"], [])          # Gym 1 stretch: approachable (SPINE Rev 14)
    elif top <= 23: t = (["SUPERPOTION"], ["SUPERPOTION"] * 2, [])   # BALANCE 1: one Super Potion up to cap 23
    elif top <= 31: t = (["SUPERPOTION"] * 2, ["HYPERPOTION"] * 2, ["SUPERPOTION"])
    elif top <= 47: t = (["HYPERPOTION"] * 2, ["FULLRESTORE"] * 2, ["HYPERPOTION"])
    elif top <= 67: t = (["FULLRESTORE"] * 2, ["FULLRESTORE"] * 3, ["HYPERPOTION"])
    else:           t = (["FULLRESTORE"] * 2, ["FULLRESTORE"] * 3, ["FULLRESTORE"])
    return list(t[diff])

def render(ttype, name, version, mons, lose, diff, cap, size_note="", mega_std=False, route=False, nobag=False):
    """diff 0 std, 1 hard, 2 casual. mons = list of P dicts (already filtered)."""
    top = max(m["lv"] for m in mons)
    out = ["#-------------------------------"]
    hdr = "[%s,%s]" % (ttype, name) if version == 0 else "[%s,%s,%d]" % (ttype, name, version)
    out.append(hdr)
    built = []
    for m in mons:
        o = dict(m)
        if diff == 1:
            o.update(m["hard"])
            # Hard is +1 level from Gym 4 on (preserving past-cap aces up to Lv 100); through cap 23 levels match Standard.
            if m.get("only") != "hard" and cap > 23 and "lv" not in m["hard"]:
                o["lv"] = min(100, m["lv"] + 1)
        elif diff == 2:
            o.update(m["casual"])
            soft = not route and casual_soft(ttype) and top >= 40
            o["lv"] = max(2, m["lv"] - (1 if route else casual_drop(top) + ((1 if top < 80 else 2 if top < 90 else 3) if soft else 0)))
            if "lv" in m["casual"]:   # an explicit Casual level wins (Gym 1 Dorian's locked troupe)
                o["lv"] = m["casual"]["lv"]
            if soft and o["item"] in CASUAL_HARD_ITEMS:
                o["item"] = "SITRUSBERRY"
        if o.get("mega") and diff in mega_modes(o, cap):
            o["item"] = o["mega"]
            o.update(o.get(("mega_set", "mega_hard", "mega_casual")[diff]) or o.get("mega_set") or {})
            o["mega_on"] = True
        built.append(o)
    items = [] if (route or nobag) else bag(top, diff)
    if diff == 2:
        for o in built:
            if o["item"] in MEGA_STONES and not o.get("mega_on"):
                o["item"] = o.get("casual_item_fallback", "SITRUSBERRY")
    held = [o for o in built if o["item"] in MEGA_STONES]
    assert len(held) <= 1, "%s %s v%d: %d Mega Stones" % (ttype, name, version, len(held))
    if held and (held[0].get("mega_on") or diff in ((0, 1) if mega_std else (1,))):
        items = ["MEGARING"] + items
    if items:
        out.append("Items = " + ",".join(items))
    out.append("LoseText = " + lose)
    for o in built:
        out.append("Pokemon = %s,%d" % (o["sp"], o["lv"]))
        if o.get("form"):
            out.append("    Form = %d" % o["form"])
        if o.get("nick"):
            out.append("    Name = %s" % o["nick"])
        if o["moves"]:
            out.append("    Moves = " + o["moves"])
        if o.get("abidx") is not None:
            out.append("    AbilityIndex = %d" % o["abidx"])
        elif o["ab"]:
            out.append("    Ability = " + o["ab"])
        if o["item"]:
            out.append("    Item = " + o["item"])
        if o.get("gender"):
            out.append("    Gender = " + o["gender"])
        out.append("    Nature = " + o["nat"])
        if o.get("iv_override") is not None or o.get("ev_override") is not None:
            # Per-mon override (Gym 1 Dorian's Meloetta holds back to Act One: BALANCE.md 1b, the Matinee rule).
            out.append("    IV = %d" % (o["iv_override"] if o.get("iv_override") is not None else std_iv(top)))
            if o.get("ev_override") is not None:
                out.append("    EV = " + str(o["ev_override"]))
            continue
        if route:
            out.append("    IV = %d" % (8, 20, 0)[diff])
            if diff == 2:
                out.append("    EV = 0")
        elif diff == 0:
            siv = std_iv(top)
            out.append("    IV = " + (TR_IV.replace("31", str(siv)) if o.get("tr") else str(siv)))
            sev = std_ev(EV[o["ev"]], cap)
            if sev:
                out.append("    EV = " + sev)
        elif diff == 1:
            hiv = hard_iv(top)
            out.append("    IV = " + (TR_IV.replace("31", str(hiv)) if o.get("tr") else str(hiv)))
            out.append("    EV = " + hard_ev(EV[o["ev"]], o["lv"]))
        else:
            out.append("    IV = %d" % casual_iv(top))
            out.append("    EV = 0")
    return "\n".join(out)

def variants(ttype, name, base, mons, lose, cap, mega_std=False, route=False, nobag=False):
    """Yields (version, text) for Standard / Hard / Casual."""
    std = [m for m in mons if m.get("only") not in ("hard",)]
    hard = [m for m in mons if m.get("only") in (None, "hard", "nocasual")]
    cas = [m for m in mons if m.get("only") is None]
    res = []
    res.append(render(ttype, name, base, std, lose, 0, cap, mega_std=mega_std, route=route, nobag=nobag))
    res.append(render(ttype, name, base + 100, hard, lose, 1, cap, mega_std=mega_std, route=route, nobag=nobag))
    res.append(render(ttype, name, base + 200, cas, lose, 2, cap, mega_std=mega_std, route=route, nobag=nobag))
    return res

OUT = []
def section(title):
    OUT.append("#===============================================================================\n# " + title +
               "\n#===============================================================================")

# ------------------------------------------------------------------------------
# WARDENS
# ------------------------------------------------------------------------------
WARDENS = []
def warden(gym, ttype, name, cap, field, lose, mons):
    WARDENS.append((gym, ttype, name, cap, field, lose, mons))

# Field logic per team: design/TRAINER_FIELD_PLAYBOOK.md. Field data: plugins/Prismfall Field Effects/1xx_Field_*.rb.
# SPINE Revision 14: Gym 1 is Dorian (Saltmere, Normal, single), Gym 2 is Tamsin (Briarwick, Bug, double).
warden(1, "LEADER_DORIAN", "Dorian", 15, "GRAND_STAGE", "Bravo! Bravissimo! The audience is yours tonight!", [
    # Gym 1, a SINGLE battle and the player's first field. REUBEN'S LOCKED TROUPE (2026-11-23; Gemini proposal
    # 2026-11-23_gen6-9-sprites-postgame-legendaries-dorian-meloetta, Part C): Smeargle, Chatot, Hisuian Zorua, Ditto,
    # Kecleon, Meloetta (ace). Std 6 / Hard 6 / Casual 4. All Normal-type theatre. Levels and sets tuned in the G1
    # harness (BALANCE.md section 9, 2026-11-23): no damaging sound move on Standard Chatot, Meloetta 14 with no item.
    # THE SHOW BUILDS. Grand Stage: Normal x1.3 (x1.5 from Encore up), damaging sound and dances x1.3 / x1.4 / x1.5,
    # Fake Out x1.5; at Standing Ovation (stage 3) +1 crit stage and Sing never misses. RELIC SONG does NOT double-stack
    # (102_Field_GrandStage.rb :not_moves) and Gym 1's Meloetta plays the "Act One Matinee" (111_Boss_DorianMatinee.rb:
    # stats x0.80 / Hard x0.85 / Casual x0.78; no boss pips, no status immunity). Counterplay: Rock and Ghost types,
    # Dark moves on Zorua and Meloetta, KO the singers before the crowd climbs.
    # 1. Set painter / curtain raiser: Fake Out and Pay Day are showpieces that build applause without hitting hard.
    P("SMEARGLE", 9, "OWNTEMPO", "ORANBERRY", "JOLLY", "FAKEOUT,PAYDAY,ENCORE,BABYDOLLEYES", "PD",
      casual={"moves": "PAYDAY,BABYDOLLEYES,TACKLE"},
      hard={"lv": 10, "item": "FOCUSSASH", "moves": "FAKEOUT,PAYDAY,ENCORE,PARTINGSHOT"}),
    # 2. Diva songbird: no Chatter / Echoed Voice / Round on Standard (each swept realistic teams on the Grand Stage).
    P("CHATOT", 11, "TANGLEDFEET", "ORANBERRY", "TIMID", "PECK,CONFIDE,ENCORE,GROWL", "S",
      casual={"lv": 10, "ab": "KEENEYE", "nat": "HARDY", "moves": "PECK,GROWL,CONFIDE"},
      hard={"lv": 13, "moves": "PECK,SING,ENCORE,TAUNT"}),
    # 3. Phantom understudy: Hisuian Zorua (Normal/Ghost); Illusion disguises it as the last party member - Meloetta.
    P("ZORUA", 11, "ILLUSION", "ORANBERRY", "TIMID", "SWIFT,SCRATCH,TORMENT,LEER", "MX", form=1,
      casual={"lv": 10, "nat": "HARDY", "moves": "SCRATCH,SPITE,TORMENT,LEER"},
      hard={"lv": 12, "item": "SYNTHETICSEED", "nat": "NAIVE", "moves": "SHADOWSNEAK,SWIFT,HONECLAWS,SPITE"}),
    # 4. Body double: Quick Powder Transform; Hard is Imposter.
    P("DITTO", 11, "LIMBER", "QUICKPOWDER", "TIMID", "TRANSFORM", "PD",
      only="nocasual", hard={"ab": "IMPOSTER", "item": "SITRUSBERRY", "nat": "JOLLY"}),
    # 5. Quick-change artist ("Costume change!"): Color Change; Hard is Protean.
    P("KECLEON", 12, "COLORCHANGE", "ORANBERRY", "HARDY", "FEINT,SHADOWSNEAK,LICK,BIND", "BA",
      only="nocasual", hard={"lv": 13, "ab": "PROTEAN", "item": "SITRUSBERRY", "nat": "ADAMANT", "moves": "FEINT,SHADOWSNEAK,THIEF,BIND"}),
    # 6. Prima Donna ace: Meloetta, Aria <-> Pirouette via Relic Song; uncatchable (a trainer's), full power is the
    #    post-game PG_MELOETTA "Crownhaven Encore" and the Festival Pageant Bout (v90).
    P("MELOETTA", 14, "SERENEGRACE", "", "HARDY", "RELICSONG,QUICKATTACK,CONFUSION,SING", "MX",
      iv_override=0, ev_override="0",
      casual={"lv": 13, "nat": "IMPISH", "moves": "RELICSONG,QUICKATTACK,CONFUSION,CONFIDE", "iv_override": 0, "ev_override": "0"},
      hard={"moves": "RELICSONG,QUICKATTACK,CONFUSION,ROCKSMASH", "iv_override": 12, "ev_override": "0"}),
])
warden(2, "LEADER_TAMSIN", "Tamsin", 19, "SILKWOOD", "Oh! You've unpicked every stitch. Well sewn, challenger.", [
    # Gym 2, a DOUBLE battle: "a thread holds because it's twisted with others". Std 4 / Hard 5 / Casual 3.
    # Silkwood: Electroweb x1.5, never misses, 30% paralysis; String Shot never misses (-3 Speed); Bug x1.5; Bug types
    # heal 1/16 a turn. In a double, Electroweb and String Shot hit BOTH foes, so the lead pair locks the player's
    # whole side down, and Struggle Bug (spread, x1.5) cuts both foes' Sp. Atk.
    # Lead pair - the twist: Surskit's Rain Dance wets the silk (every Electric move x1.2) for Joltik's Electroweb,
    # doubles Surskit's own Speed, halves Fire, and douses a Wildfire to Embers.
    # Standard is tuned down for an approachable Gym 2 (harness: realistic teams lost 25/30 to the sharper set):
    # neutral natures, Joltik at cap-5 without Protect (it outlasted every spread answer), the others at cap-4 / cap-3,
    # Absorb instead of Bug Bite, Water Gun instead of Bubble Beam,
    # Feint instead of Assurance (Assurance doubles after a partner's hit: Hard only).
    P("JOLTIK", 14, "COMPOUNDEYES", "ORANBERRY", "HARDY", "ELECTROWEB,ABSORB,STRINGSHOT,FURYCUTTER", "S",
      casual={"moves": "ELECTROWEB,FURYCUTTER,ABSORB,PROTECT"},
      hard={"item": "FOCUSSASH", "nat": "MODEST", "moves": "ELECTROWEB,STRUGGLEBUG,THUNDERWAVE,PROTECT"}),
    P("SURSKIT", 15, "SWIFTSWIM", "ORANBERRY", "HARDY", "RAINDANCE,WATERGUN,STRUGGLEBUG,QUICKATTACK", "S",
      hard={"item": "DAMPROCK", "nat": "TIMID", "moves": "RAINDANCE,BUBBLEBEAM,STRUGGLEBUG,QUICKATTACK"},
      casual={"moves": "WATERGUN,STRUGGLEBUG,QUICKATTACK,SWEETSCENT"}),
    # Hard: Rage Powder (powders x1.2 accurate here) pulls single-target hits off Bobbin.
    P("VIVILLON", 18, "COMPOUNDEYES", "SILVERPOWDER", "TIMID", "RAGEPOWDER,STRUGGLEBUG,GUST,STUNSPORE", "S",
      only="hard"),
    # The answer to the birds (DISTRIBUTION_STUDY point 2: Flying is common before Gym 2 and blunted, so the gym is
    # built to beat it, as Shelly's Rain beats Fire in Reborn). Smack Down is Rock (super effective on fliers) and
    # grounds them for the partner's Struggle Bug and String Shot; Rock Tomb slows both foes' Speed race. Bug/Rock also
    # RESISTS Fire and stands in front of the rare Fire answer; Sturdy survives one big hit. Counterplay: Water, Grass,
    # Fighting and Steel (Crabrawler's Rock Smash, Timburr's Low Kick: 4x... 2x on Bug/Rock).
    P("DWEBBLE", 16, "STURDY", "ORANBERRY", "IMPISH", "SMACKDOWN,ROCKTOMB,BUGBITE,FURYCUTTER", "BA",
      only="nocasual", hard={"ab": "SHELLARMOR", "item": "SITRUSBERRY", "moves": "SMACKDOWN,ROCKTOMB,BUGBITE,STEALTHROCK"}),
    # (Spidops, the trap spider, waits for the Festival: behind Silk Trap it held 51 of 52 realistic losses on
    # Standard and, as Hard's sixth beside Vivillon, beat prepared teams 59/60.)
    # Telluric Seed: +1 Def, +1 Sp. Def, -1 Speed - a silk cocoon. Razor Leaf hits both foes (Grass x1.2, Overgrow on).
    P("SWADLOON", 19, "OVERCOAT", "TELLURICSEED", "HARDY", "RAZORLEAF,BUGBITE,STRUGGLEBUG,PROTECT", "BA",
      nick="Bobbin", casual={"ab": "LEAFGUARD", "item": "ORANBERRY", "moves": "RAZORLEAF,BUGBITE,STRINGSHOT,PROTECT"},
      hard={"item": "EVIOLITE"}),
])
warden(3, "LEADER_MARISOL", "Marisol", 23, "WATER_SURFACE", "Ha! Tide's turned. Take the badge before I change my mind.", [
    # Water Surface already switches Swift Swim on and gives Water x1.5, so no mode brings Drizzle (rain on top of the
    # field made Water Pulse a one-hit KO at Gym 3, and Hard's Drizzle Pelipper swept prepared teams).
    # Standard (reference calibration, BALANCE 1b): four Pokemon at cap-4 .. cap, neutral natures, Water Gun on Pelipper,
    # no Dive loop. Water x1.5 on the field still makes every hit count. Grass is common before her and blunted (R3):
    # Pelipper's Flying moves, Chinchou's Spark (Water/Electric, neutral to Grass) and Lucky hold it.
    P("PELIPPER", 19, "KEENEYE", "ORANBERRY", "HARDY", "WATERGUN,WINGATTACK,SUPERSONIC,PROTECT", "BS",
      hard={"item": "SITRUSBERRY", "nat": "MODEST", "moves": "WATERPULSE,WINGATTACK,ROOST,TAILWIND"}),
    # Volt Absorb punishes the Electric answer; its own Spark is x1.5 against grounded targets. Elemental Seed: +1 Speed, Aqua Ring.
    # Standard: the lantern-fish is still a Chinchou (Lanturn walled realistic teams: 64 knockouts in 30 runs).
    # Volt Absorb still punishes the Electric answer, and its Spark is x1.5 against grounded targets. Hard: Lanturn
    # with the Elemental Seed (+1 Speed, Aqua Ring).
    P("CHINCHOU", 20, "VOLTABSORB", "ORANBERRY", "HARDY", "WATERGUN,SPARK,CONFUSERAY,SUPERSONIC", "BS",
      only="nocasual", hard={"sp": "LANTURN", "item": "SITRUSBERRY", "nat": "MODEST",
                             "moves": "BUBBLEBEAM,SPARK,CONFUSERAY,THUNDERWAVE"}),
    # Hard only: the diving-bell spider, still a Dewpider at Gym 3. Water Absorb heals it on the field. (A Water Bubble
    # Araquanid at 22 OHKO'd prepared teams with Liquidation - 122 knockouts in 60 fights - and walled Grass and
    # Electric alike; it waits for the Festival rematch.)
    P("DEWPIDER", 21, "WATERABSORB", "ORANBERRY", "ADAMANT", "BUBBLEBEAM,BUGBITE,BITE,AQUARING", "BA",
      only="hard"),
    # The swimmer: Swift Swim is on without rain here (x2 Speed). Standard brings the Buizel (a Lv 20 Floatzel took
    # 63 knockouts in 60 realistic fights with Water Pulse alone); Hard brings the Floatzel.
    P("BUIZEL", 20, "SWIFTSWIM", "ORANBERRY", "HARDY", "WATERPULSE,BITE,QUICKATTACK,SWIFT", "A",
      hard={"sp": "FLOATZEL", "moves": "AQUAJET,WATERPULSE,BITE,QUICKATTACK", "nat": "NAIVE"}),
    # Transition play (Hard): Dive drags the fight Underwater (x1.3 strike), "a current that changes direction mid-fight".
    # On Standard the Dive is gone: each Dive surfaces again with a second transform strike, so the AI looped it
    # (Water x1.5, Dive x1.5 / x1.3, strike x1.3, STAB) and it OHKO'd full-HP neutral targets every other turn - 103
    # knockouts in 60 realistic fights. Standard Lucky keeps the current instead: Whirlpool is x2 on Water Surface and
    # binds, Brine doubles on a wounded foe; Modest, special, so Lucky is a bulky trapper rather than the physical
    # sweeper (Ice Fang alone took 85 knockouts in 60 fights after the Dive went). Pelipper's Flying moves stay the
    # answer to Grass (R3). Hard keeps Adamant, Dive, Ice Fang and Dragon Dance.
    P("GYARADOS", 23, "INTIMIDATE", "ORANBERRY", "MODEST", "WHIRLPOOL,BRINE,TWISTER,BITE", "BS",
      nick="Lucky", casual={"moves": "BITE,TWISTER,BRINE,LEER"},
      hard={"item": "SITRUSBERRY", "moves": "WHIRLPOOL,BRINE,ICEFANG,BITE"}),
])
warden(4, "LEADER_ROOK", "Rook", 27, "NEON_GRID", "Cut! ...Okay, okay, that's going in the highlight reel. You earned it.", [
    # Charge reboots a blacked-out grid (2 charging moves); Bite is his hedge for the Blackout (Dark x1.3).
    P("LUXIO", 25, "INTIMIDATE", "MAGNET", "ADAMANT", "SPARK,BITE,CHARGE,ROAR", "A",
      hard={"moves": "WILDCHARGE,CRUNCH,ICEFANG,VOLTSWITCH", "item": "SITRUSBERRY"}),
    # Synthetic Seed on Neon Grid: +1 Sp. Atk and Magnet Rise - the answer to the Ground types the Gym Guide recommends.
    P("ELECTABUZZ", 25, "STATIC", "SYNTHETICSEED", "NAIVE", "SHOCKWAVE,LOWSWEEP,QUICKATTACK,CHARGE", "MX",
      only="nocasual", hard={"moves": "THUNDERPUNCH,BRICKBREAK,ICEPUNCH,QUICKATTACK", "nat": "JOLLY", "ev": "A"}),
    P("HELIOLISK", 26, "DRYSKIN", "SITRUSBERRY", "TIMID", "PARABOLICCHARGE,GRASSKNOT,QUICKATTACK,THUNDERWAVE", "S",
      only="hard"),
    # Eerie Impulse drops Sp. Atk 3 stages on this field.
    P("TOXTRICITY", 26, "PUNKROCK", "ORANBERRY", "MODEST", "SHOCKWAVE,VENOSHOCK,EERIEIMPULSE,CHARGE", "S",
      hard={"moves": "OVERDRIVE,VENOSHOCK,HYPERVOICE,VOLTSWITCH", "item": "THROATSPRAY"},
      casual={"moves": "SPARK,VENOSHOCK,NOBLEROAR,ACIDSPRAY"}),
    # Levitate dodges the quakes; Hydro Pump answers Ground types and carries the grid's 30% paralysis for Hex.
    P("ROTOM", 27, "LEVITATE", "SITRUSBERRY", "MODEST", "SHOCKWAVE,HEX,HYDROPUMP,THUNDERWAVE", "S", form=2,
      nick="Camera", casual={"moves": "SHOCKWAVE,HEX,THUNDERWAVE,CONFUSERAY"}, hard={"moves": "HYDROPUMP,THUNDERBOLT,HEX,WILLOWISP", "nat": "TIMID"}),
])
warden(5, "LEADER_SAHAR", "Sahar", 31, "DESERT", "The sand remembers everything. It will remember you, too.", [
    # Sandstorm lasts 8+3 turns here and bakes a Superbloom back to dunes. Sand Tomb x2.
    P("HIPPOPOTAS", 29, "SANDSTREAM", "SMOOTHROCK", "IMPISH", "SANDTOMB,BITE,YAWN,STEALTHROCK", "PD",
      hard={"moves": "HIGHHORSEPOWER,CRUNCH,YAWN,STEALTHROCK"}),
    P("DUGTRIO", 29, "ARENATRAP", "FOCUSSASH", "JOLLY", "DIG,SUCKERPUNCH,NIGHTSLASH,SANDTOMB", "A", only="hard",
      hard={"moves": "HIGHHORSEPOWER,SUCKERPUNCH,ROCKSLIDE,MEMENTO"}),
    # Sand Spit: hit it with the Water move that was meant to start the Superbloom and the sandstorm comes straight back.
    P("SANDACONDA", 30, "SANDSPIT", "TELLURICSEED", "IMPISH", "BULLDOZE,BRUTALSWING,GLARE,ROCKTOMB", "BPD",
      only="nocasual", hard={"moves": "HIGHHORSEPOWER,STONEEDGE,GLARE,COIL"}),
    # Fire Fang answers Grass and two Fire attacks bake the Superbloom back (stage play). Dig x1.5, Sand Tomb x2.
    P("KROKOROK", 30, "MOXIE", "EVIOLITE", "JOLLY", "CRUNCH,DIG,SANDTOMB,FIREFANG", "A",
      hard={"moves": "CRUNCH,STOMPINGTANTRUM,ROCKSLIDE,FIREFANG"},
      casual={"ab": "INTIMIDATE", "moves": "CRUNCH,DIG,SANDTOMB,SWAGGER"}),
    P("CLAYDOL", 31, "LEVITATE", "SOFTSAND", "MODEST", "EARTHPOWER,EXTRASENSORY,ANCIENTPOWER,RAPIDSPIN", "BS",
      nick="Effigy", hard={"moves": "SCORCHINGSANDS,PSYCHIC,ICEBEAM,STEALTHROCK", "item": "SITRUSBERRY"}),
])
warden(6, "LEADER_CORVIN", "Corvin", 35, "CORROSIVE_MIRE", "Hmph. Clean work. The mire doesn't give that compliment often.", [
    # DOUBLE battle (story; Prismfall.gym_battle sets it). Lead pair: Weezing spreads, Amoonguss draws the fire.
    # Never Misty Surge (it would purify the field). Transition play: Heat Wave hits both foes, ignites the marsh gas
    # (1/8 to each grounded non-Fire foe per use) and the second one burns it off to Wasteland, where quakes are halved.
    P("WEEZING", 33, "LEVITATE", "BLACKSLUDGE", "BOLD", "STRANGESTEAM,SLUDGE,HEATWAVE,PROTECT", "PD", form=1,
      casual={"moves": "STRANGESTEAM,SLUDGE,WILLOWISP,PROTECT"},
      hard={"ab": "NEUTRALIZINGGAS", "moves": "STRANGESTEAM,SLUDGEBOMB,HEATWAVE,PROTECT"}),
    # Powders are x1.25 accurate here. On Hard the doctor redirects: Rage Powder pulls single-target moves off Weezing and Ward
    # (Amoonguss only learns it at 40, so Standard gets Protect instead).
    # Round 4: Standard swaps its Venoshock (always doubled on the mire: 51 of 137 knockouts on typical teams, lead
    # slot) for Clear Smog; Ward keeps the signature Venoshock.
    P("AMOONGUSS", 34, "EFFECTSPORE", "BLACKSLUDGE", "RELAXED", "GIGADRAIN,CLEARSMOG,STUNSPORE,PROTECT", "PD",
      casual={"moves": "GIGADRAIN,VENOSHOCK,STUNSPORE,CLEARSMOG"},
      hard={"ab": "REGENERATOR", "moves": "GIGADRAIN,SLUDGEBOMB,RAGEPOWDER,SPORE"}),
    # Synthetic Seed on the Mire: +1 Atk, +1 Sp. Atk, holder poisoned - and a Poison type can't be poisoned. Tailwind for the pair.
    P("CROBAT", 33, "INNERFOCUS", "SYNTHETICSEED", "JOLLY", "CROSSPOISON,WINGATTACK,BITE,TAILWIND", "A",
      only="nocasual", hard={"moves": "CROSSPOISON,ACROBATICS,TAILWIND,TAUNT"}),
    P("SALAZZLE", 34, "CORROSION", "BLACKSLUDGE", "TIMID", "FAKEOUT,VENOSHOCK,HEATWAVE,PROTECT", "S",
      only="hard", gender="female"),
    P("DRAPION", 34, "SNIPER", "SCOPELENS", "ADAMANT", "POISONFANG,KNOCKOFF,FELLSTINGER,PROTECT", "A",
      hard={"moves": "POISONJAB,KNOCKOFF,EARTHQUAKE,PROTECT", "item": "LIFEORB"}),
    # Merciless: +1 Attack on entry here, and the mire keeps poisoning grounded foes. Baneful Bunker is his Protect;
    # Scald answers the Fire flip.
    P("TOXAPEX", 35, "MERCILESS", "BLACKSLUDGE", "BOLD", "VENOSHOCK,SCALD,BANEFULBUNKER,RECOVER", "BPD",
      nick="Ward", casual={"ab": "LIMBER", "moves": "VENOSHOCK,TOXIC,SCALD,RECOVER"},
      hard={"item": "ROCKYHELMET", "moves": "VENOSHOCK,SCALD,BANEFULBUNKER,WIDEGUARD"}),
])
warden(7, "LEADER_BRANN", "Brann", 39, "VOLCANIC", "Ha! Tempered steel! That's what you are, aye!", [
    # No Stealth Rock on this team any more: his own eruptions blow hazards away. Lava Plume and Earth Power prime eruptions
    # (+1 to his Fire types, lava on grounded foes) and three Lava Plumes re-melt Cinderglass back to Volcanic.
    P("TORKOAL", 37, "DROUGHT", "SITRUSBERRY", "BOLD", "LAVAPLUME,EARTHPOWER,WILLOWISP,CLEARSMOG", "PD",
      casual={"moves": "LAVAPLUME,BODYSLAM,WILLOWISP,PROTECT"},
      hard={"item": "HEATROCK", "moves": "LAVAPLUME,SOLARBEAM,EARTHPOWER,WILLOWISP", "nat": "MODEST", "ev": "BS"}),
    # Magma Armor: +1 Def on entry, 1/16 a turn, +1 Def/Sp. Def per eruption. Elemental Seed: +1 Atk/Sp. Atk/Speed, and Fire types can't be burned.
    # SPINE Rev 21: Mega Camerupt, the one designed weak Mega below Lv 50 (Std + Hard). Kept exactly as designed, per the
    # user: only the stone is added (it takes the Elemental Seed's place while it is held).
    P("CAMERUPT", 37, "MAGMAARMOR", "ELEMENTALSEED", "QUIET", "LAVAPLUME,EARTHPOWER,ROCKSLIDE,AMNESIA", "BS",
      only="nocasual", hard={"moves": "ERUPTION,EARTHPOWER,ANCIENTPOWER,LAVAPLUME"}, mega="CAMERUPTITE", mega_low=True),
    P("CENTISKORCH", 38, "FLASHFIRE", "CHARCOAL", "ADAMANT", "FIRELASH,LUNGE,CRUNCH,COIL", "A", only="hard"),
    P("MAGMORTAR", 38, "FLAMEBODY", "CHARCOAL", "MODEST", "FLAMETHROWER,THUNDERBOLT,CLEARSMOG,CONFUSERAY", "S",
      hard={"moves": "FLAMETHROWER,THUNDERBOLT,FOCUSBLAST,SOLARBEAM", "item": "ELEMENTALSEED"}),
    P("ARCANINE", 38, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "FLAREBLITZ,CRUNCH,EXTREMESPEED,ROAR", "A",
      casual={"moves": "FIREFANG,CRUNCH,EXTREMESPEED,ROAR"},
      hard={"ab": "FLASHFIRE", "moves": "FLAREBLITZ,WILDCHARGE,EXTREMESPEED,MORNINGSUN"}),
    # Answer to the quench: on Cinderglass Steam Engine gains Speed every turn and obsidian sharpens Rock Slide (x1.3).
    P("COALOSSAL", 39, "STEAMENGINE", "SITRUSBERRY", "BRAVE", "TARSHOT,HEATCRASH,SMACKDOWN,ROCKSLIDE", "HA",
      nick="Anvil", hard={"moves": "TARSHOT,FLAMETHROWER,STONEEDGE,HEATCRASH", "item": "WEAKNESSPOLICY", "nat": "QUIET"},
      casual={"ab": "FLAMEBODY"}),
])
warden(8, "LEADER_KAITO", "Kaito", 43, "COLOSSEUM", "...Good. Your Pokémon fight like they remember why.", [
    # Synthetic Seed on the Colosseum: +1 Attack and Focus Energy, Taunted. The seed is eaten, so Unburden doubles Speed
    # and Acrobatics is at full power; the Taunt costs an all-out attacker nothing.
    # Round 4: on Standard the seed's +1 Attack and Focus Energy stay but Unburden (double Speed) is Hard's, and Thunder
    # Punch is gone: it took 90 of 133 knockouts on typical teams and 42 of 101 on prepared ones (Flying answers).
    P("HAWLUCHA", 41, "LIMBER", "SYNTHETICSEED", "JOLLY", "BRICKBREAK,ACROBATICS,UTURN,AERIALACE", "A",
      casual={"item": "SITRUSBERRY", "moves": "BRICKBREAK,ACROBATICS,SWORDSDANCE,ROOST"},
      hard={"ab": "UNBURDEN", "moves": "HIGHJUMPKICK,AERIALACE,THROATCHOP,UTURN"}),   # round 4: Unburden Acrobatics took 46 of 130 on Hard
    P("MEDICHAM", 41, "PUREPOWER", "CHOICEBAND", "JOLLY", "HIGHJUMPKICK,ZENHEADBUTT,BULLETPUNCH,ICEPUNCH", "A",
      only="hard"),
    # No Guard: +1 Attack on entry here.
    P("MACHAMP", 42, "NOGUARD", "SITRUSBERRY", "ADAMANT", "DYNAMICPUNCH,KNOCKOFF,ROCKSLIDE,BULLETPUNCH", "HA",
      casual={"ab": "GUTS"}, hard={"moves": "DYNAMICPUNCH,KNOCKOFF,STONEEDGE,BULLETPUNCH"}),
    P("HITMONTOP", 42, "INTIMIDATE", "ASSAULTVEST", "ADAMANT", "FAKEOUT,TRIPLEKICK,RAPIDSPIN,SUCKERPUNCH", "BA",
      only="nocasual", hard={"moves": "FAKEOUT,CLOSECOMBAT,RAPIDSPIN,SUCKERPUNCH"}),
    P("CONKELDURR", 42, "GUTS", "FLAMEORB", "ADAMANT", "HAMMERARM,MACHPUNCH,ROCKSLIDE,BULKUP", "HA",
      casual={"item": "SITRUSBERRY"}, hard={"moves": "DRAINPUNCH,MACHPUNCH,KNOCKOFF,ICEPUNCH"}),
    # Inner Focus: +1 crit stage here; Scope Lens makes it 50%, a Frenzy makes it certain.
    # Round 4: Standard Memory holds a Sitrus (Inner Focus is still +1 crit stage here); the Scope Lens is Hard's.
    P("LUCARIO", 43, "INNERFOCUS", "SITRUSBERRY", "MODEST", "AURASPHERE,FLASHCANNON,DARKPULSE,NASTYPLOT", "S",
      nick="Memory", casual={"item": "SITRUSBERRY"},
      hard={"item": "LIFEORB", "ab": "JUSTIFIED", "nat": "JOLLY", "ev": "A",
            "moves": "SWORDSDANCE,CLOSECOMBAT,METEORMASH,EXTREMESPEED"},
      # SPINE Rev 21: Mega Lucario isn't a weak Mega, so it waits for his Festival draw (v92, cap 92).
      mega="LUCARIONITE"),
])
# Gym 9 = J3 is generated with the rivals (rival versioning).
warden(10, "LEADER_ANJA", "Anja", 51, "FROZEN_LAKE", "The ice held for you. It doesn't hold for many.", [
    # Freeze-Dry answers Water types; Blizzard / Freeze-Dry also refreeze a melted lake (3 big Ice moves on Water Surface).
    # Round 4: Standard Ninetales has Ice Beam and a Sitrus (a 5-turn veil); the Light Clay and snow-sure Blizzard are Hard's.
    P("NINETALES", 49, "SNOWWARNING", "SITRUSBERRY", "TIMID", "AURORAVEIL,ICEBEAM,MOONBLAST,FREEZEDRY", "S", form=1,
      casual={"moves": "AURORAVEIL,ICEBEAM,DAZZLINGGLEAM,ICYWIND", "item": "SITRUSBERRY"},
      hard={"item": "LIGHTCLAY", "moves": "AURORAVEIL,BLIZZARD,MOONBLAST,FREEZEDRY"}),
    # Rock Blast would freeze into an Ice move here, so Razor Shell is the Fire answer; it is x1.5 once the lake is open water.
    P("CLOYSTER", 49, "SKILLLINK", "WHITEHERB", "ADAMANT", "SHELLSMASH,ICICLESPEAR,RAZORSHELL,ICESHARD", "A",
      only="nocasual"),
    # SPINE Rev 21: the first Mega of "every important fight from Lv 50". Mega Glalie (Refrigerate: Double-Edge is Ice)
    # seals every crack in the lake once when it Mega Evolves (plugins/Prismfall Mega), undoing one Fire plan.
    P("GLALIE", 50, "INNERFOCUS", "NEVERMELTICE", "JOLLY", "DOUBLEEDGE,ICESHARD,CRUNCH,TAUNT", "A",
      mega="GLALITITE", hard={"moves": "DOUBLEEDGE,ICESHARD,CRUNCH,EXPLOSION"},
      casual={"moves": "DOUBLEEDGE,ICEFANG,CRUNCH,ICESHARD"}),
    # Round 4: Ice Beam on Standard (Blizzard in her snow was 25 of 143 knockouts on typical teams); Hard keeps Blizzard.
    # Round 4: Brine for Surf too (Surf was 17 of 111 knockouts on prepared teams); Hard keeps Surf.
    P("WALREIN", 50, "THICKFAT", "SITRUSBERRY", "MODEST", "ICEBEAM,BRINE,ENCORE,PROTECT", "BS",
      hard={"ab": "ICEBODY", "item": "LEFTOVERS", "nat": "BOLD", "ev": "PD", "moves": "ICEBEAM,SURF,SUPERFANG,PROTECT"}),
    # Transition play: Body Press is a "heavy blow" - three crack the lake to Water Surface (x1.3 strike), which halves
    # the challenger's Fire moves and feeds Walrein and Cloyster. Rapid Spin skates (x1.5).
    # Round 4: Standard Avalugg is Careful with a Sitrus (its Impish Body Press was the prepared teams' top killer, 27 of
    # 111); Hard keeps Impish and the Rocky Helmet.
    P("AVALUGG", 50, "STURDY", "SITRUSBERRY", "CAREFUL", "AVALANCHE,BODYPRESS,RAPIDSPIN,RECOVER", "BPD",
      casual={"moves": "AVALANCHE,BODYPRESS,IRONDEFENSE,RECOVER"}, hard={"nat": "IMPISH", "item": "ROCKYHELMET"}),
    # High Horsepower instead of Earthquake: it cracks the ice without laying Spikes on her own side, and it still works on
    # open water where quakes fail. Elemental Seed: +2 Speed for 1/8 HP. Ice Shard refreezes one crack and slides (+1 Speed).
    P("MAMOSWINE", 51, "THICKFAT", "ELEMENTALSEED", "ADAMANT", "HIGHHORSEPOWER,ICICLECRASH,ICESHARD,KNOCKOFF", "A",
      nick="Matriarch", casual={"item": "NEVERMELTICE"},
      hard={"item": "LIFEORB", "moves": "HIGHHORSEPOWER,ICICLECRASH,ICESHARD,STEALTHROCK"}),
])
warden(11, "LEADER_ODESSA", "Odessa", 55, "STORMFRONT", "Clear skies to you, flyer. You've earned the jetstream.", [
    # DOUBLE battle (story). No Drizzle: in rain the Stormfront's lightning strikes every airborne non-Electric Pokemon,
    # which is her team. Hurricane and Thunder never miss here anyway.
    # Lead pair: Pelipper's Tailwind lasts 6 turns here and its Wide Guard stops the Rock Slides and Discharges that a
    # team of fliers fears; Noivern's Hyper Voice hits both foes.
    # Round 4: on Standard only Noivern and Post carry Hurricane (x1.44 and sure-hit here: five Hurricanes were 117 of 144
    # knockouts on typical teams); the rest use Air Slash. Hard keeps every Hurricane.
    P("PELIPPER", 53, "KEENEYE", "SITRUSBERRY", "MODEST", "TAILWIND,WIDEGUARD,AIRSLASH,SCALD", "BS",
      casual={"moves": "TAILWIND,AIRSLASH,SCALD,UTURN"}, hard={"moves": "TAILWIND,WIDEGUARD,HURRICANE,SCALD"}),
    # Transition play: two Sunny Days tear the storm open -> Rainbow (added effects doubled: Air Slash flinches 60%,
    # Hurricane confuses 60%; Normal x1.5 for Hyper Voice / Boomburst).
    P("NOIVERN", 54, "INFILTRATOR", "LIFEORB", "TIMID", "HURRICANE,HYPERVOICE,AIRSLASH,SUNNYDAY", "S",
      casual={"item": "SITRUSBERRY", "moves": "AIRSLASH,HYPERVOICE,DRAGONPULSE,FLAMETHROWER"},
      hard={"moves": "HURRICANE,BOOMBURST,DRACOMETEOR,SUNNYDAY"}),
    # SPINE Rev 21: Mega Pidgeot "Post", the Gale Post's courier bird (replaces Swanna). Big Pecks: +1 Defense on entry
    # here; its Mega's No Guard Hurricane can't miss (Hurricane never misses on the Stormfront anyway).
    P("PIDGEOT", 53, "BIGPECKS", "SHARPBEAK", "TIMID", "HURRICANE,HEATWAVE,ROOST,PROTECT", "S", nick="Post",
      mega="PIDGEOTITE", hard={"moves": "HURRICANE,HEATWAVE,UTURN,PROTECT"}, casual={"moves": "AIRSLASH,HEATWAVE,ROOST,PROTECT"}),
    # Elemental Seed on the Stormfront: +1 Speed and Charge - the first Electric Revelation Dance is doubled.
    P("ORICORIO", 54, "DANCER", "ELEMENTALSEED", "TIMID", "REVELATIONDANCE,AIRSLASH,HELPINGHAND,ROOST", "S", form=1,
      only="nocasual", hard={"moves": "REVELATIONDANCE,HURRICANE,HELPINGHAND,ROOST"}),
    # The answer to Electric: Wind Power arrives charged on this field, and Electric is x1.3. Replaces Talonflame.
    P("KILOWATTREL", 54, "WINDPOWER", "SHARPBEAK", "TIMID", "THUNDERBOLT,AIRSLASH,VOLTSWITCH,PROTECT", "S",
      casual={"ab": "VOLTABSORB", "moves": "THUNDERBOLT,AIRSLASH,VOLTSWITCH,ROOST"},
      hard={"moves": "THUNDER,HURRICANE,VOLTSWITCH,PROTECT", "item": "MAGNET"}),
    P("CORVIKNIGHT", 55, "MIRRORARMOR", "LEFTOVERS", "IMPISH", "BRAVEBIRD,IRONHEAD,BULKUP,ROOST", "BPD",
      nick="Taxi", hard={"moves": "BRAVEBIRD,BODYPRESS,BULKUP,ROOST"}),
])
warden(12, "LEADER_ILSA", "Ilsa", 59, "MINDSCAPE", "...Quiet, for once. Your thoughts were very loud. I liked them.", [
    # Trick Room lasts 2 turns longer in the Mindscape (3 on the Inverse Field). Extrasensory x1.3.
    # Round 4: the Standard setter sets the room and the rocks and hits with Gyro Ball and Payback; its field-boosted
    # Extrasensory (29 of 131 knockouts on typical teams) is Hard's.
    P("BRONZONG", 57, "LEVITATE", "MENTALHERB", "RELAXED", "TRICKROOM,GYROBALL,PAYBACK,STEALTHROCK", "PD", tr=True,
      hard={"moves": "TRICKROOM,GYROBALL,PSYCHIC,EXPLOSION"}),
    # SPINE Rev 21: Mega Slowbro (Shell Armor) replaces Musharna - a Mega for a Trick Room team. Calm Mind is also a
    # soothing move: two of them calm a Nightmare back into a Dream.
    P("SLOWBRO", 57, "REGENERATOR", "LEFTOVERS", "QUIET", "PSYCHIC,SCALD,CALMMIND,SLACKOFF", "BS", tr=True,
      mega="SLOWBRONITE", hard={"moves": "PSYSHOCK,SCALD,TRICKROOM,SLACKOFF"},
      casual={"moves": "PSYCHIC,SCALD,YAWN,SLACKOFF"}),
    P("ESPEON", 58, "MAGICBOUNCE", "LIFEORB", "TIMID", "PSYCHIC,SHADOWBALL,DAZZLINGGLEAM,CALMMIND", "S",
      casual={"ab": "SYNCHRONIZE", "item": "SITRUSBERRY"}),
    P("GOTHITELLE", 58, "COMPETITIVE", "LEFTOVERS", "QUIET", "PSYCHIC,THUNDERBOLT,TRICKROOM,CALMMIND", "BS", tr=True,
      only="nocasual", hard={"ab": "SHADOWTAG", "moves": "PSYCHIC,THUNDERBOLT,TRICKROOM,TAUNT"}),
    # Round 4: Leftovers on Standard (a Trick Room Life Orb Psychic one-shot full-HP neutral targets); Hard's Life Orb.
    P("REUNICLUS", 58, "MAGICGUARD", "LEFTOVERS", "QUIET", "PSYCHIC,FOCUSBLAST,SHADOWBALL,RECOVER", "BS", tr=True,
      casual={"item": "SITRUSBERRY"}, hard={"item": "LIFEORB"}),
    # Transition play: Psychic Noise is a damaging sound move - the third one cracks the dream into the Inverse Field
    # (x1.3 strike), where the Dark, Ghost and Bug answers are resisted and Psychic hits Dark types for double.
    P("HATTERENE", 59, "MAGICBOUNCE", "SITRUSBERRY", "QUIET", "PSYCHICNOISE,DAZZLINGGLEAM,MYSTICALFIRE,TRICKROOM", "BS",
      tr=True, nick="Hush", casual={"moves": "PSYCHIC,DAZZLINGGLEAM,MYSTICALFIRE,TRICKROOM"},
      hard={"item": "LIFEORB", "moves": "PSYCHICNOISE,DAZZLINGGLEAM,MYSTICALFIRE,CALMMIND"}),
])
warden(13, "LEADER_BASTIAN", "Bastian", 63, "CRYSTAL_CAVERN", "Flawless cut. I'd set you in a crown if I had one left.", [
    # Light moves x1.5 here (Power Gem, Dazzling Gleam); two of them also relight a darkened cavern. Screens last 2 turns longer.
    P("CARBINK", 61, "STURDY", "LIGHTCLAY", "BOLD", "STEALTHROCK,POWERGEM,DAZZLINGGLEAM,REFLECT", "PD",
      hard={"moves": "STEALTHROCK,POWERGEM,DAZZLINGGLEAM,LIGHTSCREEN"}),
    # Transition play: a miner's blast. Explosion (Galvanized, x1.3 strike) shatters the crystals -> Cave, where Rock is x1.5,
    # Stealth Rock cuts twice as deep and Aurorus's Hyper Voice echoes (x1.5).
    P("GOLEM", 61, "GALVANIZE", "SITRUSBERRY", "ADAMANT", "DOUBLEEDGE,STONEEDGE,EARTHQUAKE,EXPLOSION", "BA", form=1,
      only="nocasual"),
    P("AURORUS", 62, "REFRIGERATE", "SITRUSBERRY", "MODEST", "HYPERVOICE,ANCIENTPOWER,EARTHPOWER,FLASHCANNON", "BS",
      casual={"moves": "HYPERVOICE,ANCIENTPOWER,EARTHPOWER,THUNDERWAVE"},
      hard={"item": "CHOICESPECS"}),
    # SPINE Rev 21: Mega Aerodactyl "Amber", the miner's fossil (replaces Lycanroc). No Theme exception: Mega Tyranitar's
    # Sand Stream would darken his own Crystal Cavern; Aerodactyl's Tough Claws doesn't touch it.
    P("AERODACTYL", 62, "PRESSURE", "LIFEORB", "JOLLY", "ROCKSLIDE,DUALWINGBEAT,CRUNCH,ICEFANG", "A", nick="Amber",
      mega="AERODACTYLITE", hard={"moves": "STONEEDGE,DUALWINGBEAT,FIREFANG,DRAGONDANCE"},
      casual={"moves": "ROCKSLIDE,AERIALACE,CRUNCH,ICEFANG"}),
    P("RHYPERIOR", 62, "SOLIDROCK", "ASSAULTVEST", "ADAMANT", "STONEEDGE,EARTHQUAKE,MEGAHORN,ICEPUNCH", "HA"),
    # Sand Stream is gone: a sandstorm blots out his own crystals (-> Dark Crystal). Magical Seed: +1 Sp. Atk and a Light
    # Screen (7 turns here) against the Water and Grass specials; Power Gem is a light move.
    P("GIGALITH", 63, "STURDY", "MAGICALSEED", "BRAVE", "STONEEDGE,EARTHQUAKE,BODYPRESS,POWERGEM", "HA",
      nick="Geode", casual={"item": "SITRUSBERRY", "moves": "STONEEDGE,EARTHQUAKE,HEAVYSLAM,ROCKPOLISH"},
      hard={"item": "WEAKNESSPOLICY", "moves": "STONEEDGE,EARTHQUAKE,BODYPRESS,METEORBEAM"}),
])
warden(14, "LEADER_YSOLDE", "Ysolde", 67, "HOLLOW_CATHEDRAL", "The candles are still lit. ...Morwen would have liked you.", [
    # Will-O-Wisp never misses here.
    P("SABLEYE", 65, "PRANKSTER", "LEFTOVERS", "CAREFUL", "WILLOWISP,FOULPLAY,RECOVER,SHADOWSNEAK", "SD",
      hard={"moves": "WILLOWISP,FOULPLAY,RECOVER,TAUNT"}, mega="SABLENITE", mega_modes=(0, 2)),
    # Answer to a consecration (3 holy moves, e.g. Dazzling Gleam): two Ghost rites by a Ghost type bring the spirits back.
    # Curse here, Destiny Bond on Gengar.
    P("SPIRITOMB", 65, "INFILTRATOR", "SITRUSBERRY", "ADAMANT", "SUCKERPUNCH,SHADOWSNEAK,WILLOWISP,CURSE", "HA",
      only="nocasual", hard={"moves": "SUCKERPUNCH,POLTERGEIST,WILLOWISP,CURSE"}),
    # Round 4: Shadow Punch (never misses) instead of Poltergeist on Standard; Hard keeps Poltergeist.
    P("DUSKNOIR", 66, "PRESSURE", "LEFTOVERS", "IMPISH", "SHADOWSNEAK,SHADOWPUNCH,BRICKBREAK,PAINSPLIT", "BPD",
      hard={"moves": "SHADOWSNEAK,POLTERGEIST,BRICKBREAK,WILLOWISP"}),
    # Mummy: +1 Sp. Def on entry; Magical Seed: +1 Sp. Def more. Body Press answers the Dark types.
    P("COFAGRIGUS", 66, "MUMMY", "MAGICALSEED", "BOLD", "SHADOWBALL,WILLOWISP,BODYPRESS,PAINSPLIT", "PD",
      casual={"item": "SITRUSBERRY", "moves": "SHADOWBALL,WILLOWISP,TOXICSPIKES,PAINSPLIT"},
      hard={"moves": "SHADOWBALL,BODYPRESS,IRONDEFENSE,PAINSPLIT"}),
    # Round 4: Standard Gengar holds a Sitrus (its Life Orb Shadow Ball and Sludge Bomb were 48 of 144 knockouts).
    P("GENGAR", 66, "CURSEDBODY", "SITRUSBERRY", "TIMID", "SHADOWBALL,SLUDGEBOMB,FOCUSBLAST,DESTINYBOND", "S",
      casual={"item": "SITRUSBERRY", "moves": "SHADOWBALL,SLUDGEBOMB,FOCUSBLAST,WILLOWISP"},
      hard={"item": "LIFEORB", "moves": "SHADOWBALL,SLUDGEBOMB,FOCUSBLAST,PERISHSONG"}, mega="GENGARITE", mega_modes=(1,)),
    # Ghostfire: Fire moves also hit as Ghost; Mystical Fire x1.3.
    P("CHANDELURE", 67, "FLASHFIRE", "SPELLTAG", "MODEST", "SHADOWBALL,MYSTICALFIRE,ENERGYBALL,CALMMIND", "S",
      nick="Vigil", hard={"item": "CHOICESPECS", "ab": "INFILTRATOR", "nat": "TIMID",
                          "moves": "SHADOWBALL,FIREBLAST,ENERGYBALL,TRICK"}),
])
warden(15, "LEADER_MAGNUS", "Magnus", 71, "FACTORY", "Efficient. Unexpected. I'll have to redesign around you.", [
    # Nobody on this team uses a quake or an explosion any more: three quakes wreck his own Factory. Gyro Ball x1.5.
    P("FERROTHORN", 69, "IRONBARBS", "ROCKYHELMET", "RELAXED", "STEALTHROCK,LEECHSEED,POWERWHIP,GYROBALL", "PD", tr=True),
    # Sand Rush can't work indoors (no sandstorm in the Factory): Mold Breaker and Drill Run instead.
    P("EXCADRILL", 69, "MOLDBREAKER", "LIFEORB", "ADAMANT", "DRILLRUN,IRONHEAD,ROCKSLIDE,SWORDSDANCE", "A",
      only="nocasual", hard={"item": "FOCUSSASH", "moves": "DRILLRUN,IRONHEAD,ROCKSLIDE,RAPIDSPIN"}),
    P("KINGAMBIT", 70, "DEFIANT", "BLACKGLASSES", "ADAMANT", "KOWTOWCLEAVE,IRONHEAD,SUCKERPUNCH,SWORDSDANCE", "HA",
      hard={"ab": "SUPREMEOVERLORD", "item": "LEFTOVERS"}),
    # Field engine. Synthetic Seed: +1 Attack, +1 Speed. Shift Gear also gives +1 Defense and Gear Grind is x2 here.
    # Answer to the wrecking flip: Magnet Rise dodges the quakes (+1 Speed here) and, with Wild Charge, restarts a
    # Scrapyard (3 charging moves -> Factory).
    # Round 4: Standard Mark One starts the line by hand (a Sitrus; Shift Gear is +1 Defense here too): with the seed's
    # +1 Attack, +1 Speed on entry its x2 Gear Grind took 53 of 102 knockouts on prepared Standard teams and 40 of 130 on
    # prepared Hard ones, so every mode starts it by hand.
    P("KLINKLANG", 70, "CLEARBODY", "SITRUSBERRY", "ADAMANT", "SHIFTGEAR,GEARGRIND,WILDCHARGE,MAGNETRISE", "A",
      nick="Mark One", casual={"item": "SITRUSBERRY", "moves": "GEARGRIND,WILDCHARGE,SUBSTITUTE,MAGNETRISE"},
      hard={"moves": "GEARGRIND,WILDCHARGE,MAGNETRISE,AUTOTOMIZE"}),
    P("SCIZOR", 70, "TECHNICIAN", "METALCOAT", "ADAMANT", "BULLETPUNCH,UTURN,KNOCKOFF,SWORDSDANCE", "HA",
      hard={"item": "LIFEORB", "moves": "BULLETPUNCH,UTURN,DUALWINGBEAT,SWORDSDANCE"}),
    # Hammer Arm is a hammer (x1.3) and replaces Earthquake.
    P("METAGROSS", 71, "CLEARBODY", "ASSAULTVEST", "ADAMANT", "METEORMASH,ZENHEADBUTT,HAMMERARM,BULLETPUNCH", "HA",
      nick="Engine", hard={"nat": "JOLLY", "ev": "A", "moves": "METEORMASH,ZENHEADBUTT,HAMMERARM,ICEPUNCH"},
      mega="METAGROSSITE"),
])
warden(16, "LEADER_NYX", "Nyx", 75, "NEW_MOON", "Lights on. ...Huh. You were real the whole time.", [
    # DOUBLE battle (story: the illusion double). Lead pair: Prankster screens beside Weavile's Fake Out.
    P("GRIMMSNARL", 73, "PRANKSTER", "LIGHTCLAY", "CAREFUL", "REFLECT,LIGHTSCREEN,SPIRITBREAK,FAKEOUT", "SD",
      hard={"moves": "REFLECT,LIGHTSCREEN,SPIRITBREAK,TAUNT"}),
    # Stage play: Magical Seed on the New Moon gives +1 accuracy and Focus Energy and pulls the field down into the Abyss
    # (shadow moves x1.4, the challenger's accuracy x0.8). Night Slash then always crits.
    # Round 4: Knock Off for Icicle Crash on Standard (Weavile took 47 of 144 knockouts); Hard keeps Triple Axel.
    P("WEAVILE", 73, "PRESSURE", "MAGICALSEED", "JOLLY", "FAKEOUT,NIGHTSLASH,KNOCKOFF,ICESHARD", "A",
      casual={"item": "SITRUSBERRY", "moves": "KNOCKOFF,ICICLECRASH,ICESHARD,TAUNT"},
      hard={"ab": "PICKPOCKET", "moves": "FAKEOUT,NIGHTSLASH,TRIPLEAXEL,ICESHARD"}),
    # SPINE Rev 21: Mega Absol "Omen" (replaces Malamar): Magic Bounce guards the Illusion games; Night Slash and Sucker
    # Punch are shadow moves under the New Moon.
    P("ABSOL", 74, "SUPERLUCK", "SCOPELENS", "ADAMANT", "NIGHTSLASH,SUCKERPUNCH,PLAYROUGH,PROTECT", "A", nick="Omen",
      mega="ABSOLITE", hard={"moves": "KNOCKOFF,SUCKERPUNCH,PLAYROUGH,SWORDSDANCE"}),
    # Moonlight fails under the New Moon: Wish instead.
    # Snarl is a Dark spread move (x1.5 here) that cuts both foes' Sp. Atk; Helping Hand for the sweeper beside it.
    P("UMBREON", 74, "INNERFOCUS", "LEFTOVERS", "CALM", "FOULPLAY,SNARL,HELPINGHAND,WISH", "SD",
      casual={"moves": "SNARL,HELPINGHAND,WISH,PROTECT"},
      hard={"ab": "SYNCHRONIZE", "moves": "FOULPLAY,SNARL,HELPINGHAND,PROTECT"}),
    # Night Daze never misses and three of them deepen the New Moon to an Abyss. Flamethrower is for the Lamplight
    # (Fire x1.2) and Sludge Bomb for the Fairy types who lit it.
    P("ZOROARK", 75, "ILLUSION", "LIFEORB", "TIMID", "NIGHTDAZE,FLAMETHROWER,SLUDGEBOMB,NASTYPLOT", "S",
      nick="Nobody", casual={"item": "SITRUSBERRY", "moves": "NIGHTDAZE,FLAMETHROWER,FOCUSBLAST,NASTYPLOT"},
      hard={"item": "CHOICESPECS", "moves": "NIGHTDAZE,FLAMETHROWER,FOCUSBLAST,SLUDGEBOMB"}),
    P("HONCHKROW", 74, "SUPERLUCK", "SITRUSBERRY", "ADAMANT", "NIGHTSLASH,BRAVEBIRD,SUCKERPUNCH,HEATWAVE", "A",
      only="nocasual", hard={"ab": "MOXIE", "item": "LIFEORB", "moves": "NIGHTSLASH,BRAVEBIRD,SUCKERPUNCH,SUPERPOWER"}),
])
warden(17, "LEADER_CELESTINE", "Celestine", 80, "FAIRY_TALE", "And so the tale turns its final page. Happily, I hope.", [
    # Lead pair: Tinkaton (Fake Out) + Alcremie (Helping Hand on Tinkaton's hammer).
    # The knight: Steel x1.3, hammers swing true. Fake Out buys Alcremie a turn.
    P("TINKATON", 79, "MOLDBREAKER", "SITRUSBERRY", "JOLLY", "FAKEOUT,GIGATONHAMMER,PLAYROUGH,KNOCKOFF", "A",
      casual={"moves": "GIGATONHAMMER,PLAYROUGH,KNOCKOFF,STEALTHROCK"}),
    # DOUBLE battle (story: "the knight and the dragon").
    # Magical Seed on Fairy Tale: +1 Sp. Atk, +1 Sp. Def, no cost. Helping Hand for the partner (Decorate was the first
    # pick, but the v21 AI only aims a NearOther move at foes, so it never decorated its partner in the harness).
    # Round 4: Protect for Mystical Fire on Standard (Alcremie's seeded spread Gleam and Fire were 52 of 142 knockouts).
    P("ALCREMIE", 78, "AROMAVEIL", "MAGICALSEED", "BOLD", "HELPINGHAND,DAZZLINGGLEAM,PROTECT,RECOVER", "BS",
      casual={"item": "LEFTOVERS"}, hard={"moves": "CALMMIND,DRAININGKISS,MYSTICALFIRE,RECOVER"}),
    # SPINE Rev 23: a Z-move instead of a Mega. Gloaming's dusk-chapels still sing the whole Hymn, and they tuned this
    # sliver of Glassfall glass for the costume-ghost of the storybook: Mimikium Z, Play Rough -> Let's Snuggle Forever
    # (190, Fairy; Fairy x1.5 on Fairy Tale). NPCs need no ring for a crystal (design/Z_MOVES.md 4).
    P("MIMIKYU", 78, "DISGUISE", "MIMIKIUMZ", "JOLLY", "PLAYROUGH,SHADOWCLAW,SHADOWSNEAK,SWORDSDANCE", "A"),
    # Fire is no Steel answer here (dragonfire: Fire also hits as Dragon, which Steel resists). Superpower is.
    # Round 4: Thick Fat on Standard; Huge Power is Hard's (and the Festival's).
    P("AZUMARILL", 79, "THICKFAT", "SITRUSBERRY", "ADAMANT", "AQUAJET,PLAYROUGH,LIQUIDATION,SUPERPOWER", "HA",
      only="nocasual", hard={"ab": "HUGEPOWER", "moves": "AQUAJET,PLAYROUGH,SUPERPOWER,BELLYDRUM"}),
    # "Vigilant" guards: Follow Me draws the Steel and Poison hits meant for the ace; Dazzling Gleam hits both foes.
    P("TOGEKISS", 79, "SERENEGRACE", "LEFTOVERS", "BOLD", "FOLLOWME,AIRSLASH,DAZZLINGGLEAM,AURASPHERE", "BS",
      nick="Vigilant", casual={"moves": "AIRSLASH,DAZZLINGGLEAM,AURASPHERE,ROOST"}),
    # Ace per the story bible. Pixilate Hyper Voice hits both foes; Draining Kiss x2 here (and it wakes sleepers); three
    # Fairy attacks tame a roused Dragon's Den back into Fairy Tale with a x1.3 strike.
    P("SYLVEON", 80, "PIXILATE", "PIXIEPLATE", "MODEST", "HYPERVOICE,DRAININGKISS,PSYSHOCK,CALMMIND", "BS",
      nick="Vow", casual={"ab": "CUTECHARM", "moves": "MOONBLAST,DRAININGKISS,PSYSHOCK,CALMMIND"},
      hard={"item": "LEFTOVERS"}),
])
warden(18, "LEADER_SIGRUN", "Sigrun", 85, "DRAGONS_DEN", "The den is quiet. That has not happened in thirty years. Go, Sovereign-to-be.", [
    # Round 4: no Scarf Outrage on Standard (59 of 144 knockouts on typical teams): Soft Sand and Dragon Claw. Hard keeps it.
    P("FLYGON", 83, "LEVITATE", "SOFTSAND", "JOLLY", "EARTHQUAKE,DRAGONCLAW,UTURN,STONEEDGE", "A",
      hard={"item": "CHOICESCARF", "moves": "EARTHQUAKE,OUTRAGE,UTURN,FIREPUNCH"}),
    # Clanging Scales x2 re-opens a cooled Cave into the Den; Flash Cannon is the Fairy answer.
    # Round 4: Standard Kommo-o attacks (Sitrus, Flamethrower for Clangorous Soul); Throat Spray + Clangorous Soul is Hard's.
    P("KOMMOO", 83, "BULLETPROOF", "SITRUSBERRY", "TIMID", "CLANGINGSCALES,AURASPHERE,FLASHCANNON,FLAMETHROWER", "S",
      casual={"moves": "DRAGONCLAW,AURASPHERE,FLAMETHROWER,POISONJAB", "item": "SITRUSBERRY"},
      hard={"item": "THROATSPRAY", "moves": "CLANGOROUSSOUL,CLANGINGSCALES,AURASPHERE,FLASHCANNON"}),
    # Multiscale in the Den: Dragon's weaknesses become neutral. Dragon Dance gives +2 Speed here. Replaces Goodra.
    # Round 4: Roost for Dragon Dance on Standard (+2 Speed per dance here; its Fire Punch was the prepared teams' killer).
    # Standard Dragonite is Inner Focus: Multiscale (weaknesses neutral in the Den) is Hard's and the Festival's.
    P("DRAGONITE", 84, "INNERFOCUS", "LUMBERRY", "ADAMANT", "ROOST,DRAGONCLAW,EXTREMESPEED,FIREPUNCH", "A",
      only="nocasual", hard={"ab": "MULTISCALE", "moves": "DRAGONDANCE,DRAGONCLAW,EXTREMESPEED,EARTHQUAKE"}),
    # Round 4: Standard Haxorus doesn't dance (Dragon Dance is +2 Speed here; Dreamwing keeps the team's one dance).
    P("HAXORUS", 84, "MOLDBREAKER", "LUMBERRY", "JOLLY", "PROTECT,DRAGONCLAW,EARTHQUAKE,POISONJAB", "A",
      casual={"item": "SITRUSBERRY", "moves": "DRAGONCLAW,EARTHQUAKE,POISONJAB,PROTECT"},
      hard={"moves": "DRAGONDANCE,OUTRAGE,EARTHQUAKE,CLOSECOMBAT"}),
    # Transition play: one Draco Meteor turns a Cave straight back into the Den (x1.3 strike).
    # Round 4: Dragon Fang on Standard (its Life Orb Dragon Darts were the prepared teams' top killer); Hard's Life Orb.
    P("DRAGAPULT", 84, "CLEARBODY", "DRAGONFANG", "NAIVE", "DRAGONDARTS,DRACOMETEOR,FLAMETHROWER,UTURN", "MX",
      casual={"item": "SITRUSBERRY", "moves": "DRAGONPULSE,FLAMETHROWER,UTURN,HEX"}, hard={"ab": "INFILTRATOR", "item": "LIFEORB"}),
    # "The hoard protects its own": an Amulet Coin holder can't be statused in the Den.
    P("SALAMENCE", 85, "INTIMIDATE", "AMULETCOIN", "NAIVE", "DRAGONDANCE,OUTRAGE,EARTHQUAKE,FIREBLAST", "MX",
      nick="Dreamwing", casual={"item": "SITRUSBERRY", "moves": "DRAGONCLAW,FLY,EARTHQUAKE,FIREFANG"},
      hard={"nat": "ADAMANT", "ev": "A", "moves": "DRAGONDANCE,DOUBLEEDGE,EARTHQUAKE,ROOST"},
      mega="SALAMENCITE", mega_set={"nat": "ADAMANT", "ev": "A", "moves": "DRAGONDANCE,DOUBLEEDGE,EARTHQUAKE,DRAGONCLAW"},
      mega_hard={"moves": "DRAGONDANCE,DOUBLEEDGE,EARTHQUAKE,ROOST"}, mega_casual={"moves": "DRAGONCLAW,DOUBLEEDGE,EARTHQUAKE,FIREFANG"}),
])

# ------------------------------------------------------------------------------
# RIVAL STARTER SETS: battle -> {line: (species, moves, item, nature, ev)}
# The Gen 1 line is written; Prismfall Core swaps it to the player's generation.
# ------------------------------------------------------------------------------
LINES = {"GRASS": ["BULBASAUR", "IVYSAUR", "VENUSAUR"],
         "FIRE": ["CHARMANDER", "CHARMELEON", "CHARIZARD"],
         "WATER": ["SQUIRTLE", "WARTORTLE", "BLASTOISE"]}
SETS = {  # stage -> line -> (moves std, moves hard, nature, ev, item std, item hard)
    0: {"GRASS": ("TACKLE,GROWL,VINEWHIP", "TACKLE,GROWL,VINEWHIP,GROWTH", "MODEST", "S", None, "ORANBERRY"),
        "FIRE": ("SCRATCH,GROWL,EMBER", "SCRATCH,GROWL,EMBER", "MODEST", "S", None, "ORANBERRY"),
        "WATER": ("TACKLE,TAILWHIP,WATERGUN", "TACKLE,TAILWHIP,WATERGUN,WITHDRAW", "MODEST", "S", None, "ORANBERRY")},
    1: {"GRASS": ("RAZORLEAF,LEECHSEED,POISONPOWDER,VINEWHIP", "RAZORLEAF,LEECHSEED,SLEEPPOWDER,SEEDBOMB", "ADAMANT", "A",
                  "ORANBERRY", "SITRUSBERRY"),
        "FIRE": ("FIREFANG,DRAGONBREATH,SCRATCH,SMOKESCREEN", "FIREFANG,DRAGONBREATH,SCRATCH,SMOKESCREEN", "NAIVE", "MX",
                 "ORANBERRY", "SITRUSBERRY"),
        "WATER": ("WATERPULSE,BITE,RAPIDSPIN,PROTECT", "WATERPULSE,BITE,RAPIDSPIN,AQUATAIL", "ADAMANT", "A",
                  "ORANBERRY", "SITRUSBERRY")},
    2: {"GRASS": ("PETALBLIZZARD,SLUDGEBOMB,GROWTH,SYNTHESIS", "GIGADRAIN,SLUDGEBOMB,EARTHQUAKE,SYNTHESIS", "MODEST", "BS",
                  "SITRUSBERRY", "BLACKSLUDGE"),
        "FIRE": ("FLAMETHROWER,AIRSLASH,DRAGONPULSE,FOCUSBLAST", "FLAMETHROWER,AIRSLASH,DRAGONPULSE,FOCUSBLAST", "TIMID", "S",
                 "SITRUSBERRY", "LIFEORB"),
        "WATER": ("HYDROPUMP,ICEBEAM,FLASHCANNON,RAPIDSPIN", "HYDROPUMP,ICEBEAM,DARKPULSE,SHELLSMASH", "MODEST", "S",
                  "SITRUSBERRY", "WHITEHERB")},
}
SLOT_LINE = {"RIVAL_KESTREL": {0: "FIRE", 1: "WATER", 2: "GRASS"},
             "RIVAL_JUNO": {0: "WATER", 1: "GRASS", 2: "FIRE"},
             "LEADER_JUNO": {0: "WATER", 1: "GRASS", 2: "FIRE"}}

def starter_mon(ttype, slot, stage, lv, hidden_on_hard=False, pos_note="", moves=None, item=None, casual=None):
    """moves / item: {line: value} Standard overrides for this battle. They only show when the player picked a Gen 1
    starter: for any other generation Core swaps the species and regenerates its level-up moves (item kept)."""
    line = SLOT_LINE[ttype][slot]
    ms, mh, nat, ev, it, ith = SETS[stage][line]
    if moves and line in moves:
        ms = moves[line]
    if item and line in item:
        it = item[line]
    sp = LINES[line][stage]
    hard = {"moves": mh, "item": ith}
    if hidden_on_hard:
        hard["abidx"] = 2
    return P(sp, lv, None, it, nat, ms, ev, abidx=0, hard=hard, casual=(casual or {}).get(line))

RIVALS = []
def rival(ttype, name, num, cap, lose, build):
    RIVALS.append((ttype, name, num, cap, lose, build))

# --- Kestrel -----------------------------------------------------------------
rival("RIVAL_KESTREL", "Kestrel", 1, 7, "Whatever. Beginner's luck. Don't get used to it.", lambda s: [
    # K1, the tutorial on Ferrow's Landing (can be lost). Reborn's Cain / Victoria and Rejuvenation's Ren open with a
    # Lv 5 starter and BASIC moves (Reborn's Litten: Scratch / Growl; Ren's Froakie: Pound / Growl). Kestrel picks the
    # starter with the type edge, so on Standard it has no type move yet: with Ember / Water Gun / Vine Whip at Lv 5 it
    # won 60 of 60 against realistic Lv 5 starters (the story has a win line, "...With the type disadvantage").
    # Hard keeps the type move and adds Starly; Casual is Lv 3. (Core resets the moves of a non-Gen 1 pick to its
    # level-up set, which may include the type move: an upset is still on.)
    P("STARLY", 5, "KEENEYE", None, "JOLLY", "TACKLE,GROWL,QUICKATTACK", "A", only="hard"),
    dict(starter_mon("RIVAL_KESTREL", s, 0, 5,
                     moves={"FIRE": "SCRATCH,GROWL", "WATER": "TACKLE,TAILWHIP", "GRASS": "TACKLE,GROWL"}),
         hard={"moves": SETS[0][SLOT_LINE["RIVAL_KESTREL"][s]][1], "item": "ORANBERRY"}),
])
rival("RIVAL_KESTREL", "Kestrel", 2, 23, "...Fine. Stay out of the Hollow's way, then. I mean it.", lambda s: [
    # K2 is on the Gullcry Cliffs (MOUNTAIN): Rock x1.5, Flying x1.2, wind moves x1.3, Tailwind 2 turns longer. Reference
    # rivals at this point (Reborn's Fern 2, Rejuvenation's Ren 4) bring four Pokemon at cap-3 .. cap-1 with items.
    # Staravia's Telluric Seed gives +1 Speed and a Tailwind (6 turns here) for his side; Sandile's Rock Tomb is x1.5
    # on the cliffs and slows; Moxie snowballs. Counterplay: Protect / switch out the Tailwind turns, Water and Grass for
    # Sandile, Ghost and Dark for Morwen.
    P("STARAVIA", 21, "INTIMIDATE", "TELLURICSEED", "JOLLY", "WINGATTACK,QUICKATTACK,AERIALACE,ENDEAVOR", "A",
      only="nocasual", hard={"moves": "WINGATTACK,QUICKATTACK,AERIALACE,UTURN"}),
    P("SANDILE", 21, "MOXIE", "ORANBERRY", "JOLLY", "BITE,ROCKTOMB,SANDTOMB,HONECLAWS", "A", only="nocasual",
      hard={"moves": "BITE,ROCKTOMB,DIG,HONECLAWS"}),
    # Hard only: the Deino that becomes Hydreigon (K5+), already mean.
    P("DEINO", 21, "HUSTLE", "ORANBERRY", "ADAMANT", "DRAGONBREATH,BITE,HEADBUTT,ROAR", "A", only="hard"),
    P("HONEDGE", 21, "NOGUARD", "ORANBERRY", "ADAMANT", "SLASH,SHADOWSNEAK,AERIALACE,FURYCUTTER", "BA",
      nick="Morwen", hard={"moves": "SHADOWSNEAK,SLASH,AERIALACE,FURYCUTTER", "item": "EVIOLITE"},
      casual={"moves": "SHADOWSNEAK,AERIALACE,FURYCUTTER,TACKLE"}),   # Casual Lv 19: Slash is a Lv 20 move
    starter_mon("RIVAL_KESTREL", s, 1, 23),
])
rival("RIVAL_KESTREL", "Kestrel", 3, 35, "She had a seat, and a Plate... You don't get it. Nobody does.", lambda s: [
    # Round 4: five on Standard (Scyther joins; Casual keeps three) and one level up: a typical six at the cap won 98%
    # against the four at 31-33 (Reborn's Cain 3 and Rejuvenation's Ren at this point bring 4-6 at cap-4 .. cap).
    P("STARAVIA", 33, "INTIMIDATE", "SHARPBEAK", "JOLLY", "AERIALACE,QUICKATTACK,TAKEDOWN,DOUBLETEAM", "A",
      hard={"ab": "RECKLESS", "moves": "BRAVEBIRD,QUICKATTACK,DOUBLEEDGE,UTURN"}),
    P("SCYTHER", 33, "TECHNICIAN", "EVIOLITE", "JOLLY", "AERIALACE,BUGBITE,QUICKATTACK,SWORDSDANCE", "A", only="nocasual"),
    # K3 is in the Bone Sands (DESERT): Sand Tomb x2, Dig x1.5, and special attacks do x0.67 to the burrowed Ground type.
    P("KROKOROK", 33, "MOXIE", "SOFTSAND", "JOLLY", "CRUNCH,DIG,SANDTOMB,SWAGGER", "A", only="nocasual",
      hard={"moves": "CRUNCH,STOMPINGTANTRUM,ROCKSLIDE,FIREFANG", "item": "EVIOLITE"}),
    P("DOUBLADE", 34, "NOGUARD", "EVIOLITE", "ADAMANT", "SLASH,SHADOWSNEAK,IRONHEAD,AERIALACE", "BA",
      nick="Morwen", hard={"moves": "NIGHTSLASH,SHADOWSNEAK,IRONHEAD,SWORDSDANCE"}),
    starter_mon("RIVAL_KESTREL", s, 1, 35),
])
rival("RIVAL_KESTREL", "Kestrel", 4, 43, "Keep the title. I'm not here for a title.", lambda s: [
    # K4 is the Ironreach Open final (COLOSSEUM): Close Combat x1.2, Retaliate x1.3, every knockout feeds the crowd (+1 Attack,
    # on top of Krookodile's Moxie), Technician Bullet Punch is a punch (x1.2).
    # Round 4: Standard Staraptor trades Double-Edge for Quick Attack and Krookodile is Intimidate (no Moxie on top of
    # the crowd's +1): the two took 70 of 130 knockouts on typical teams. Hard keeps both.
    P("STARAPTOR", 41, "INTIMIDATE", "SHARPBEAK", "JOLLY", "CLOSECOMBAT,AERIALACE,RETALIATE,QUICKATTACK", "A",
      hard={"ab": "RECKLESS", "item": "CHOICEBAND", "moves": "BRAVEBIRD,CLOSECOMBAT,DOUBLEEDGE,UTURN"}),
    P("ZWEILOUS", 41, "HUSTLE", "EVIOLITE", "ADAMANT", "DRAGONRUSH,CRUNCH,HEADBUTT,WORKUP", "A", only="hard"),
    P("KROOKODILE", 41, "INTIMIDATE", "SITRUSBERRY", "JOLLY", "CRUNCH,EARTHQUAKE,ROCKSLIDE,SWAGGER", "A", only="nocasual",
      hard={"ab": "MOXIE", "moves": "KNOCKOFF,EARTHQUAKE,STONEEDGE,CLOSECOMBAT", "item": "LIFEORB"}),
    P("SCIZOR", 41, "TECHNICIAN", "METALCOAT", "ADAMANT", "BULLETPUNCH,XSCISSOR,AERIALACE,SWORDSDANCE", "HA",
      hard={"moves": "BULLETPUNCH,UTURN,KNOCKOFF,SWORDSDANCE", "item": "LIFEORB"}),
    P("DOUBLADE", 42, "NOGUARD", "EVIOLITE", "ADAMANT", "NIGHTSLASH,SHADOWCLAW,IRONHEAD,SWORDSDANCE", "BA",
      nick="Morwen"),
    starter_mon("RIVAL_KESTREL", s, 2, 42),
])
def kestrel_late(lvs, mis, lose_num, ov=None):
    """ov: {SPECIES: {field: value}} per-battle field tweaks (Standard set; 'hard'/'casual' keys replace those dicts).
    SPINE Rev 21: Kestrel has no ring until Morwen's Ring reaches him (design/MEGA_EVOLUTION.md 1.2), so no Mega here.
    Morwen's Mismagius (K7 on) takes Krookodile's place, so his Scizor stays: if the PC gives him the ring in Ch18,
    plugins/Prismfall Mega hands that Scizor the Scizorite and the ring at K8 (MORWEN_RING)."""
    a, b, c, d, st, ace = lvs
    ov = ov or {}
    def f(s):
        team = [
            # Round 4: Standard Staraptor is Intimidate with a Sharp Beak; Choice Band + Reckless (Hard, and K9's promoted
            # sets) made its Brave Bird the top killer of every late rival fight (27-36 of ~140 knockouts on typical teams).
            P("STARAPTOR", a, "INTIMIDATE", "SHARPBEAK", "JOLLY", "BRAVEBIRD,CLOSECOMBAT,DOUBLEEDGE,UTURN", "A",
              casual={"ab": "INTIMIDATE", "item": "SITRUSBERRY"}, hard={"ab": "RECKLESS", "item": "CHOICEBAND"},
              only=("nocasual" if mis else None)),
        ]
        if mis:
            team.append(P("MISMAGIUS", b, "LEVITATE", "LIFEORB", "TIMID", "SHADOWBALL,MYSTICALFIRE,THUNDERBOLT,NASTYPLOT", "S",
                          casual={"item": "SITRUSBERRY"}, hard={"moves": "SHADOWBALL,DAZZLINGGLEAM,THUNDERBOLT,NASTYPLOT"}))
        else:
            team.append(P("KROOKODILE", b, "MOXIE", "LIFEORB", "JOLLY", "KNOCKOFF,EARTHQUAKE,STONEEDGE,CLOSECOMBAT", "A",
                          only="nocasual"))
        team.append(P("SCIZOR", c, "TECHNICIAN", "LIFEORB", "ADAMANT", "BULLETPUNCH,UTURN,KNOCKOFF,SWORDSDANCE", "HA",
                      casual={"item": "METALCOAT"}))
        if d < 64:
            team.append(P("ZWEILOUS", d, "HUSTLE", "EVIOLITE", "ADAMANT", "DRAGONRUSH,CRUNCH,BODYSLAM,WORKUP", "A",
                          casual={"moves": "DRAGONBREATH,CRUNCH,BODYSLAM,WORKUP"},
                          hard={"moves": "OUTRAGE,CRUNCH,ZENHEADBUTT,DRAGONTAIL"}))
        else:
            team.append(P("HYDREIGON", d, "LEVITATE", "CHOICESPECS", "TIMID", "DRACOMETEOR,DARKPULSE,FLAMETHROWER,UTURN", "S",
                          casual={"item": "SITRUSBERRY"}, hard={"moves": "DRACOMETEOR,DARKPULSE,FLASHCANNON,UTURN"}))
        st_m = starter_mon("RIVAL_KESTREL", s, 2, st, hidden_on_hard=True)
        team.append(st_m)
        team.append(P("AEGISLASH", ace, "STANCECHANGE", "LEFTOVERS", "QUIET", "KINGSSHIELD,SHADOWBALL,SACREDSWORD,SHADOWSNEAK", "BS",
                      nick="Morwen", hard={"item": "WEAKNESSPOLICY", "moves": "KINGSSHIELD,SHADOWBALL,CLOSECOMBAT,SHADOWSNEAK"}))
        for i, m in enumerate(team):
            if m["sp"] in ov:
                team[i] = dict(m, **ov[m["sp"]])
        return team
    return f
# K5, Skyreach (STORMFRONT): Brave Bird x1.2; Smack Down is x2 on the airship deck and grounds fliers for Earthquake.
rival("RIVAL_KESTREL", "Kestrel", 5, 55, "Meridian's paying for my next Ball. Funny how that works.",
      kestrel_late((52, 52, 53, 52, 54, 54), False, 5, ov={
          "KROOKODILE": {"moves": "KNOCKOFF,EARTHQUAKE,SMACKDOWN,CLOSECOMBAT"},
          "SCIZOR": {"moves": "BULLETPUNCH,UTURN,DUALWINGBEAT,SWORDSDANCE"}}))
# K6, Gravenmoor (HOLLOW_CATHEDRAL): Ghost x1.5 for Morwen's blade; the veil is thin, so Staraptor's Double-Edge hits Ghosts;
# Hydreigon's Flamethrower is ghostfire (also Ghost). Spell Tag on the blade.
rival("RIVAL_KESTREL", "Kestrel", 6, 67, "She burned her own name. For YOU. ...Get out of my sight.",
      kestrel_late((64, 64, 65, 65, 66, 66), False, 6, ov={
          "AEGISLASH": {"item": "SPELLTAG"}}))
# K7, Gloaming (FAIRY_TALE): "he insists he's the knight". Sacred Sword is a blade (x1.3) and King's Shield gives +1 Defense.
# Transition play: Hydreigon's Dragon Pulse is x1.5 here and the third Dragon attack rouses the Dragon's Den (x1.3 strike),
# where it takes x0.83 and Fairy loses its boost. Flash Cannon (Steel x1.3) is for the Fairy types.
rival("RIVAL_KESTREL", "Kestrel", 7, 80, "They all want to use you. Fine. Walk into Crownhaven. I'll be waiting.",
      kestrel_late((77, 77, 78, 78, 79, 79), True, 7, ov={
          "HYDREIGON": {"item": "LIFEORB", "moves": "DRAGONPULSE,DARKPULSE,FLASHCANNON,FLAMETHROWER",
                        "hard": {"moves": "DRAGONPULSE,DARKPULSE,FLASHCANNON,EARTHPOWER"},
                        "casual": {"item": "SITRUSBERRY"}}}))
# K8 / K9, Festival semifinal (PRISM_ARENA): the arena opens with Fire, Water, Grass, so the starter (advantage over the
# player's) and Hydreigon's coverage carry the opening. Magical Seed on the arena: +1 Sp. Atk, +1 Sp. Def, no cost.
PRISM_KESTREL = {"AEGISLASH": {"item": "MAGICALSEED", "hard": {"item": "WEAKNESSPOLICY", "moves": "KINGSSHIELD,SHADOWBALL,CLOSECOMBAT,SHADOWSNEAK"}},
                 "HYDREIGON": {"moves": "DRACOMETEOR,DARKPULSE,FLAMETHROWER,EARTHPOWER", "item": "LIFEORB",
                               "hard": {"moves": "DRACOMETEOR,DARKPULSE,FLASHCANNON,EARTHPOWER"}, "casual": {"item": "SITRUSBERRY"}}}
rival("RIVAL_KESTREL", "Kestrel", 8, 94, "If I lost, I lost to you. Not to them. ...That's enough.",
      kestrel_late((90, 91, 92, 92, 93, 94), True, 8, ov=PRISM_KESTREL))

def kestrel_fallen(s_):
    team = promote(kestrel_late((90, 91, 92, 92, 93, 94), True, 9, ov=PRISM_KESTREL)(s_))
    for i, m in enumerate(team):
        if m["sp"] == "STARAPTOR":   # (was Krookodile, which Mismagius replaces from K7; the namesake raptor goes instead)
            # The Gauntlet: Techno Blast's type follows its Drive; with the Burn Drive it opens on the arena's Fire turn.
            team[i] = P("GENESECT", 91, "DOWNLOAD", "BURNDRIVE", "HASTY", "TECHNOBLAST,IRONHEAD,THUNDERBOLT,UTURN", "MX",
                        nick="Gauntlet", form=2, casual={"item": "SITRUSBERRY", "form": 0, "moves": "UTURN,IRONHEAD,THUNDERBOLT,FLAMETHROWER"})
    return team
rival("RIVAL_KESTREL", "Kestrel", 9, 94, "...It won't let go. Why won't it let go?", kestrel_fallen)

# --- Juno --------------------------------------------------------------------
rival("RIVAL_JUNO", "Juno", 1, 15, "Aww, you're so good at this! Okay, again soon, okay?", lambda s: [
    # J1 is on Saltmere's promenade green (MEADOW, set by TRAINER_FIELDS), just before Gym 1: Grass and Bug x1.2, Fairy Wind
    # and Razor Leaf x1.5 in the breeze, Leaf Guard always on, powders x1.25 accurate.
    # Transition play: Cottonee's Prankster Grassy Terrain - or Petilil's two tending moves (Growth, Aromatherapy) - turn
    # the Meadow into a Flower Garden, the field she will defend at Gym 9 (Grass x1.5 from stage 2).
    # Reference: Reborn's Fern 0 (three at 13-14, Oran Berry, Potion) and Rejuvenation's Ren (four at 13-16): Std 4 here.
    # Counterplay: two Fire attacks burn the Meadow away (one in sun); Flying and Poison for the Grass types.
    P("COTTONEE", 13, "PRANKSTER", "ORANBERRY", "BOLD", "FAIRYWIND,MEGADRAIN,GRASSYTERRAIN,STUNSPORE", "SD",
      only="nocasual"),
    P("PETILIL", 13, "OWNTEMPO", "ORANBERRY", "MODEST", "MEGADRAIN,GROWTH,AROMATHERAPY,STUNSPORE", "S", only="nocasual"),
    P("BOUNSWEET", 13, "LEAFGUARD", "ORANBERRY", "ADAMANT", "RAZORLEAF,RAPIDSPIN,PLAYNICE,SPLASH", "BA",
      nick="Sweetpea", hard={"item": "EVIOLITE", "moves": "RAZORLEAF,RAPIDSPIN,PLAYNICE,MAGICALLEAF"},
      casual={"moves": "RAPIDSPIN,PLAYNICE,SPLASH"}),
    # Hard only: the farm's Fidough (Fairy; Own Tempo), Covet and Bite.
    P("FIDOUGH", 13, "OWNTEMPO", "ORANBERRY", "IMPISH", "COVET,BITE,LICK,TAILWHIP", "BA", only="hard"),
    starter_mon("RIVAL_JUNO", s, 0, 15, moves={"GRASS": "VINEWHIP,RAZORLEAF,LEECHSEED,TACKLE",
                                              "FIRE": "EMBER,DRAGONBREATH,SCRATCH,SMOKESCREEN",
                                              "WATER": "WATERGUN,RAPIDSPIN,TACKLE,WITHDRAW"},
                item={"GRASS": "ORANBERRY", "FIRE": "ORANBERRY", "WATER": "ORANBERRY"}),
])
rival("RIVAL_JUNO", "Juno", 2, 35, "That's not his name in the ledger. It can't be. ...Good battle, though.", lambda s: [
    # J2 is on Mirefen's stilt-walk (CORROSIVE_MIRE), where her Grass moves also hit as Poison. Transition play: a Prankster
    # Misty Terrain cleanses the mire to open water (-> Water Surface), which her Grass types resist and which lasts 7 turns.
    # Round 4: five on Standard (Floette "Everbloom" joins) and a level up: a typical six won 100% against four at 31-33.
    P("WHIMSICOTT", 33, "PRANKSTER", "SITRUSBERRY", "TIMID", "LEECHSEED,ENERGYBALL,MISTYTERRAIN,MOONBLAST", "S",
      casual={"moves": "LEECHSEED,ENERGYBALL,COTTONSPORE,FAIRYWIND"},
      hard={"moves": "LEECHSEED,ENERGYBALL,MOONBLAST,MISTYTERRAIN"}),
    # Ever-Bloom (SPINE Rev 12): the white Floette that becomes J3's Florges "Everbloom". Hard only here.
    P("FLOETTE", 33, "FLOWERVEIL", "SITRUSBERRY", "CALM", "PETALBLIZZARD,MAGICALLEAF,WISH,FAIRYWIND", "SD", form=4,
      nick="Everbloom", only="nocasual"),
    P("LILLIGANT", 33, "OWNTEMPO", "MIRACLESEED", "MODEST", "ENERGYBALL,TEETERDANCE,SLEEPPOWDER,QUIVERDANCE", "S",
      only="nocasual", hard={"moves": "GIGADRAIN,PETALDANCE,SLEEPPOWDER,QUIVERDANCE"}),
    P("STEENEE", 34, "LEAFGUARD", "EVIOLITE", "ADAMANT", "RAZORLEAF,STOMP,RAPIDSPIN,PLAYNICE", "BA",
      nick="Sweetpea", hard={"moves": "SEEDBOMB,STOMP,RAPIDSPIN,PLAYROUGH"}),
    # Round 4: the stage-1 starter brings its strongest level-up attacks (Gen 1 picks; Core regenerates other lines).
    starter_mon("RIVAL_JUNO", s, 1, 35, moves={"GRASS": "SEEDBOMB,TAKEDOWN,LEECHSEED,RAZORLEAF",
                                              "FIRE": "FLAMETHROWER,DRAGONBREATH,SLASH,FIREFANG",
                                              "WATER": "AQUATAIL,WATERPULSE,BITE,RAPIDSPIN"}),
])
rival("LEADER_JUNO", "Juno", 3, 47, "I'm crying. I said I would. ...Take it. The Meadow badge is yours.", lambda s: [
    # Gardener. Telluric Seed: +1 Sp. Def, Ingrain, garden +1 stage on entry; Prankster Growth and Leech Seed each add a stage
    # (and regrow what Fire prunes; from Embers two of them bring the Meadow back).
    P("WHIMSICOTT", 45, "PRANKSTER", "TELLURICSEED", "TIMID", "LEECHSEED,GROWTH,ENERGYBALL,MOONBLAST", "S",
      casual={"item": "LEFTOVERS"}, hard={"moves": "LEECHSEED,GROWTH,MOONBLAST,TAILWIND"}),
    # Ever-Bloom (SPINE Rev 12): the white Florges is the bridal blossom, and replaces Shiinotic. Flower Veil: the
    # garden grows a stage when it enters and her Grass types can't be statused or have stats lowered beside it.
    # Grassy Terrain grows it again and lasts 8 turns here.
    P("FLORGES", 45, "FLOWERVEIL", "SITRUSBERRY", "CALM", "MOONBLAST,PETALBLIZZARD,GRASSYTERRAIN,WISH", "SD", form=4,
      nick="Everbloom", only="nocasual", hard={"moves": "MOONBLAST,PETALDANCE,GRASSYTERRAIN,WISH"}),
    P("ROSERADE", 46, "NATURALCURE", "MIRACLESEED", "TIMID", "GIGADRAIN,SLUDGEBOMB,SHADOWBALL,TOXICSPIKES", "S",
      only="hard", nick="Rowan"),
    # Petal Dance is a petal move (up to x1.5 on top of Grass) and Own Tempo never tires of it. Aromatherapy grows the garden.
    P("LILLIGANT", 46, "OWNTEMPO", "MIRACLESEED", "MODEST", "PETALDANCE,GIGADRAIN,AROMATHERAPY,QUIVERDANCE", "S",
      casual={"moves": "PETALDANCE,GIGADRAIN,STUNSPORE,QUIVERDANCE"},
      hard={"moves": "PETALDANCE,GIGADRAIN,SLEEPPOWDER,QUIVERDANCE"}),
    starter_mon("LEADER_JUNO", s, 2, 46),
    # Acrobatics (full power once the Sitrus is eaten) is for the Bug and Grass types that feast in her garden.
    P("TSAREENA", 47, "QUEENLYMAJESTY", "SITRUSBERRY", "ADAMANT", "TROPKICK,PLAYROUGH,ACROBATICS,UTURN", "A",
      nick="Sweetpea", casual={"ab": "LEAFGUARD", "moves": "TROPKICK,LOWSWEEP,PLAYROUGH,UTURN"},
      hard={"item": "LIFEORB", "moves": "POWERWHIP,HIGHJUMPKICK,KNOCKOFF,UTURN"}),
])
rival("RIVAL_JUNO", "Juno", 4, 90, "We started on the same dock. ...You grew more. I'm so glad it was you.", lambda s: [
    # Round 4: Wish for Calm Mind on Standard (Calm Mind Moonblast was 57 of 133 knockouts on typical teams).
    P("FLORGES", 86, "FLOWERVEIL", "LEFTOVERS", "CALM", "MOONBLAST,GIGADRAIN,WISH,SYNTHESIS", "SD", form=4,
      nick="Everbloom", hard={"moves": "MOONBLAST,GIGADRAIN,CALMMIND,SYNTHESIS"}),
    P("WHIMSICOTT", 87, "PRANKSTER", "LEFTOVERS", "TIMID", "LEECHSEED,ENERGYBALL,MOONBLAST,TAILWIND", "S",
      hard={"moves": "LEECHSEED,MOONBLAST,ENCORE,TAILWIND"}),
    # J4 is on the PRISM_ARENA. Magical Seed there: +1 Sp. Atk, +1 Sp. Def - set up with Quiver Dance in the three quiet
    # opening turns; the Meadow Plate's turn (Flower Garden, rounds 10-12) is hers.
    P("LILLIGANT", 87, "OWNTEMPO", "MAGICALSEED", "TIMID", "PETALDANCE,GIGADRAIN,SLEEPPOWDER,QUIVERDANCE", "S",
      casual={"item": "MIRACLESEED", "moves": "PETALDANCE,GIGADRAIN,STUNSPORE,QUIVERDANCE"}, hard={"item": "LIFEORB"}),
    # SPINE Rev 21: Rowan's ring answers her at last. Mega Gardevoir "Veil" (replaces Comfey; Pixilate Hyper Voice hits
    # both sides of a double too). Not the starter: Core swaps it to the player's generation, and most lines have no Mega.
    P("GARDEVOIR", 88, "TRACE", "MEADOWPLATE", "MODEST", "HYPERVOICE,PSYCHIC,MYSTICALFIRE,CALMMIND", "BS", nick="Veil",
      mega="GARDEVOIRITE", hard={"moves": "HYPERVOICE,PSYCHIC,FOCUSBLAST,CALMMIND"}),
    starter_mon("RIVAL_JUNO", s, 2, 89, hidden_on_hard=True),
    P("TSAREENA", 90, "QUEENLYMAJESTY", "LIFEORB", "JOLLY", "POWERWHIP,HIGHJUMPKICK,KNOCKOFF,UTURN", "A",
      nick="Sweetpea", casual={"item": "SITRUSBERRY"}, hard={"item": "CHOICEBAND"}),
])

rival("RIVAL_JUNO", "Juno", 7, 97, "We did it. We actually did it.", lambda s: [
    P("WHIMSICOTT", 95, "PRANKSTER", "LEFTOVERS", "TIMID", "TAILWIND,MOONBLAST,ENCORE,LEECHSEED", "S"),
    starter_mon("RIVAL_JUNO", s, 2, 96, hidden_on_hard=True),
    P("TSAREENA", 97, "QUEENLYMAJESTY", "LIFEORB", "JOLLY", "POWERWHIP,HIGHJUMPKICK,KNOCKOFF,UTURN", "A", nick="Sweetpea"),
])

# ------------------------------------------------------------------------------
# BOSSES
# ------------------------------------------------------------------------------
ADMINS = []  # villain admins: full sets, Std/Hard/Casual (versions 0/100/200; later rematches 1, 2, ...)
ADMINS.append(("Map 120 Briarwick - first admin battle (Act I; before Gym 2 since SPINE Rev 14)", "HOLLOW_THISTLE", "Thistle", 19,
    "Lowmarsh is glass now. Remember that when you sleep.", [
    # Thistle fights at the pylon in Briarwick (SILKWOOD). A weaver's team (02_FACTIONS: Bug/Poison) plus the glassed
    # Phantump she named for her village. Bug x1.5, Grass x1.2, powders x1.2 accurate (Poison Powder, Stun Spore).
    # She lets the wood burn: if the player sets it ablaze, Embers favour Grass and Ghost and heal her Grass types,
    # and Leech Seed + Ingrain-style regrowth (two growing moves) turn the ash into a Meadow.
    # Dustox is a Bug-type flier: it glides on the silk (Flying x1.2) and Shield Dust ignores the player's add-ons.
    P("DUSTOX", 16, "SHIELDDUST", "ORANBERRY", "BOLD", "GUST,STRUGGLEBUG,POISONPOWDER,CONFUSION", "BS",
      casual={"moves": "GUST,BUGBITE,CONFUSION,HARDEN"}),
    P("WHIRLIPEDE", 17, "POISONPOINT", "ORANBERRY", "IMPISH", "POISONTAIL,BUGBITE,PROTECT,IRONDEFENSE", "BPD", only="hard"),
    P("FOONGUS", 17, "EFFECTSPORE", "ORANBERRY", "RELAXED", "MEGADRAIN,STUNSPORE,GROWTH,ASTONISH", "PD",
      only="nocasual", hard={"ab": "REGENERATOR"}),
    P("PHANTUMP", 18, "NATURALCURE", "SITRUSBERRY", "ADAMANT", "BRANCHPOKE,ASTONISH,LEECHSEED,WILLOWISP", "HA",
      nick="Lowmarsh", casual={"moves": "BRANCHPOKE,ASTONISH,LEECHSEED,CONFUSERAY"},
      hard={"ab": "HARVEST", "moves": "BRANCHPOKE,SHADOWCLAW,LEECHSEED,WILLOWISP"}),
]))
ADMINS.append(("Map 160 Ebbmouth - Teo Reyes, Ebbmouth Hollow cell (recurring: later battles use versions 1, 2, ...)", "HOLLOW_TEO", "Teo", 23,
    # still masked when he loses (story/23_SCRIPT_CH4.md asks for this line; "Tell my sister—" suits a later version)
    "Not now — not NOW, it's jammed—", [
    # Teo fights on the stalled mill-race (WATER_SURFACE, set by TRAINER_FIELDS): Water x1.5 and Swift Swim doubles Speed
    # with no rain. No transition play on purpose - this is the fight before Gym 3 teaches the field.
    P("CARVANHA", 19, "ROUGHSKIN", "ORANBERRY", "JOLLY", "AQUAJET,BITE,POISONFANG,SCARYFACE", "A",
      only="nocasual", hard={"ab": "SPEEDBOOST", "moves": "AQUAJET,CRUNCH,POISONFANG,ICEFANG", "item": "FOCUSSASH"}),
    P("BASCULIN", 20, "RECKLESS", "SITRUSBERRY", "ADAMANT", "AQUAJET,BITE,FLAIL,TAILWHIP", "A", only="hard",
      hard={"moves": "WATERFALL,CRUNCH,AQUAJET,PSYCHICFANGS"}),
    P("ARROKUDA", 20, "SWIFTSWIM", "ORANBERRY", "ADAMANT", "AQUAJET,BITE,FURYATTACK,AGILITY", "A",
      hard={"moves": "LIQUIDATION,BITE,AQUAJET,CLOSECOMBAT", "item": "MYSTICWATER"}),
    P("CHEWTLE", 21, "SWIFTSWIM", "SITRUSBERRY", "ADAMANT", "BITE,HEADBUTT,WATERGUN,PROTECT", "BA", nick="Snapper", casual={"ab": "STRONGJAW", "moves": "BITE,WATERGUN,PROTECT,TACKLE"},
      hard={"moves": "BITE,LIQUIDATION,ICEFANG,PROTECT", "item": "EVIOLITE"}),
]))
BOSSES = []
BOSSES.append(("CHAMPION_VALEN", "Valen", 96, "Order, not justice. I chose order... Perhaps the land will forgive us both.", [
    # PRISM_ARENA: three quiet rounds, then the Plates turn every three rounds in a fixed order (Fire, Water, Grass,
    # Electric, Ice, Fighting, Ground, ...). "Order" is his theme, so the team is ordered to meet each Plate as it rises.
    # Quiet rounds: the Crownhaven bells set Stealth Rock and Trick Room.
    P("BRONZONG", 92, "LEVITATE", "LEFTOVERS", "RELAXED", "STEALTHROCK,GYROBALL,PSYCHIC,TRICKROOM", "PD",
      hard={"moves": "STEALTHROCK,GYROBALL,EARTHQUAKE,EXPLOSION"}),
    # Flame Plate (rounds 4-6, Volcanic): Fiery Dance x1.5. Magical Seed on the arena: +1 Sp. Atk, +1 Sp. Def.
    # Round 4: Standard Volcarona dances on its own (Sitrus): the arena's Magical Seed on top of Quiver Dance made its Bug
    # Buzz the prepared teams' top killer (33 of 109). Hard has Heavy-Duty Boots.
    P("VOLCARONA", 94, "FLAMEBODY", "SITRUSBERRY", "TIMID", "QUIVERDANCE,FIERYDANCE,BUGBUZZ,GIGADRAIN", "S",
      casual={"item": "SITRUSBERRY", "moves": "FIERYDANCE,BUGBUZZ,GIGADRAIN,PSYCHIC"}, hard={"item": "HEAVYDUTYBOOTS"}),
    # Splash Plate (7-9, Water Surface): Swift Swim is on without rain; his own Rain Dance keeps it on afterwards.
    P("KINGDRA", 94, "SWIFTSWIM", "MYSTICWATER", "MODEST", "DRACOMETEOR,HYDROPUMP,ICEBEAM,RAINDANCE", "S",
      casual={"ab": "SNIPER", "item": "SCOPELENS", "moves": "DRAGONPULSE,HYDROPUMP,ICEBEAM,FOCUSENERGY"},
      hard={"item": "LIFEORB"}),
    # Meadow Plate (10-12) for Leaf Blade, Fist Plate (19-21, Colosseum) for Close Combat; Justified gets +1 Attack there.
    P("GALLADE", 94, "JUSTIFIED", "LIFEORB", "JOLLY", "CLOSECOMBAT,PSYCHOCUT,LEAFBLADE,SWORDSDANCE", "A",
      casual={"item": "SITRUSBERRY", "moves": "PSYCHOCUT,LEAFBLADE,KNOCKOFF,PROTECT"},
      hard={"moves": "CLOSECOMBAT,ZENHEADBUTT,KNOCKOFF,SWORDSDANCE"}, mega="GALLADITE"),
    # Zap Plate (13-15, Neon Grid) for Thunderbolt, Icicle Plate (16-18, Frozen Lake) for Freeze-Dry.
    P("LAPRAS", 93, "WATERABSORB", "ASSAULTVEST", "MODEST", "FREEZEDRY,HYDROPUMP,THUNDERBOLT,SPARKLINGARIA", "BS",
      nick="Ferry"),
    # Earth Plate (22-24, Desert): Ground x1.2 and Thousand Arrows grounds whatever is left in the air.
    # Round 4: Dragon Tail for Outrage on Standard (prepared teams won 48% of the Final); Hard keeps Outrage / Coil.
    P("ZYGARDE", 96, "POWERCONSTRUCT", "LEFTOVERS", "ADAMANT", "THOUSANDARROWS,DRAGONTAIL,DRAGONDANCE,STONEEDGE", "BA",
      casual={"ab": "AURABREAK", "moves": "THOUSANDARROWS,DRAGONTAIL,CRUNCH,GLARE"},
      hard={"moves": "THOUSANDARROWS,OUTRAGE,COIL,STONEEDGE"}),
]))
BOSSES.append(("MERIDIAN_VOSS", "Aurelian", 100, "The god owes us. It owes ME. ...This isn't over. Machines don't grieve.", [
    # PRISM_ARENA, "things men made". Ordered for the arena's opening: gears spin up in the quiet rounds; Archaludon
    # (Steel/Dragon, neutral to Fire) takes the Flame Plate's turn that the rest of a Steel team dreads; Magnezone gets the
    # Splash Plate's turn (Electric x1.5 against grounded targets) and later the Zap Plate's.
    # SPINE Rev 21: Mega Ampharos "Lumen" (replaces Klinklang), Meridian's lamp - "light for everyone" - on Voss's own
    # Resonance band. Dragon resists the first four Plates (Fire, Water, Grass, Electric); Mold Breaker.
    P("AMPHAROS", 96, "STATIC", "SITRUSBERRY", "MODEST", "THUNDERBOLT,DRAGONPULSE,FOCUSBLAST,AGILITY", "BS", nick="Lumen",
      mega="AMPHAROSITE", hard={"moves": "THUNDERBOLT,DRAGONPULSE,FOCUSBLAST,POWERGEM"}),
    P("ARCHALUDON", 97, "STAMINA", "POWERHERB", "MODEST", "ELECTROSHOT,FLASHCANNON,DRACOMETEOR,BODYPRESS", "BS",
      casual={"item": "SITRUSBERRY", "moves": "THUNDERBOLT,FLASHCANNON,DRAGONPULSE,BODYPRESS"}),
    # Magical Seed on the arena: +1 Sp. Atk, +1 Sp. Def.
    P("MAGNEZONE", 96, "MAGNETPULL", "MAGICALSEED", "MODEST", "THUNDERBOLT,FLASHCANNON,VOLTSWITCH,BODYPRESS", "BS",
      casual={"item": "SITRUSBERRY", "moves": "THUNDERBOLT,FLASHCANNON,VOLTSWITCH,THUNDERWAVE"},
      hard={"item": "CHOICESPECS", "moves": "THUNDERBOLT,FLASHCANNON,VOLTSWITCH,TRIATTACK"}),
    P("GOLURK", 97, "NOGUARD", "LIFEORB", "ADAMANT", "DYNAMICPUNCH,EARTHQUAKE,POLTERGEIST,STONEEDGE", "HA",
      nick="Gilder", casual={"item": "SITRUSBERRY", "ab": "IRONFIST"}),
    # Tri Attack x1.3 on the arena, with Adaptability.
    P("PORYGONZ", 99, "ADAPTABILITY", "CHOICESCARF", "TIMID", "TRIATTACK,DARKPULSE,ICEBEAM,THUNDERBOLT", "S",
      casual={"item": "SITRUSBERRY"}, hard={"moves": "HYPERBEAM,TRIATTACK,SHADOWBALL,ICEBEAM", "item": "CHOICESPECS"}),
    # Project NULL: Core / Bosses swap its Memory to the ascendant Plate's type (BALANCE.md 6).
    P("SILVALLY", 100, "RKSSYSTEM", "STEELMEMORY", "JOLLY", "MULTIATTACK,CRUSHCLAW,FLAMECHARGE,SWORDSDANCE", "A",
      form=8, nick="NULL", hard={"moves": "MULTIATTACK,PARTINGSHOT,FLAMECHARGE,SWORDSDANCE"},
      casual={"moves": "MULTIATTACK,CRUSHCLAW,FLAMECHARGE,SCARYFACE"}),
]))

# ------------------------------------------------------------------------------
# FESTIVAL CHOICE-DRAW TEAMS + STORY EXTRAS (design/NARRATIVE_KEYS.md §7)
# ------------------------------------------------------------------------------
def promote(mons, lead=None):
    """Hard sets become the Standard sets (Hard keeps them); optional new lead."""
    out = []
    for m in mons:
        n = dict(m); n["hard"] = dict(m["hard"]); n["casual"] = dict(m["casual"])
        for k, v in m["hard"].items():
            if k != "item" or v not in MEGA_STONES:
                n[k] = v
        out.append(n)
    if lead is not None:
        out.insert(0, out.pop(lead))
    return out

def relevel(mons, levels):
    return [dict(m, lv=l) for m, l in zip(mons, levels)]

def warden_mons(name):
    for gym, tt, nm, cap, field, lose, mons in WARDENS:
        if nm == name:
            return [m for m in mons if m.get("only") != "hard"] + [m for m in mons if m.get("only") == "hard"]

def drop_only(mons):
    return [dict(m, only=None) for m in mons]

def patch(mons, sp, **kw):
    """Copy of mons with one species' Standard fields replaced (hard=/casual= replace those dicts)."""
    assert any(m["sp"] == sp for m in mons), sp
    return [dict(m, **kw) if m["sp"] == sp else m for m in mons]

EXTRA = []  # (note, ttype, name, base_version, cap, lose, mons, mega_std)
def X(note, tt, nm, v, cap, lose, mons, mega_std=False):
    EXTRA.append((note, tt, nm, v, cap, lose, mons, mega_std))

# ------------------------------------------------------------------------------
# Ch4 Ebbmouth (story/23_SCRIPT_CH4.md; mapgen/layouts/story_ch4.py), before Gym 3 (cap 23): the Bereaved of the
# Ebbmouth cell, Lv 20-22, Water / Dark / Poison with no Electric or Grass. v1 = the night on the towpath (a DOUBLE:
# TrainerBattle.start(:HOLLOW_GRUNT_M, "Bereaved", 1, :HOLLOW_GRUNT_F, "Bereaved", 1), :WATER_SURFACE); v2 = the
# Reyes Cellar's rearguard (166, two singles). Version 0 of the grunt types is Saltmere's "Grunt" pair.
X("Ch4 Ebbmouth, the night (160) - the Bereaved on the towpath, double (first)", "HOLLOW_GRUNT_M", "Bereaved", 1, 23,
  "Go on, then. Stand on the bank and watch it all go.", [
    P("BASCULIN", 20, "RECKLESS", "ORANBERRY", "ADAMANT", "AQUAJET,BITE,FLAIL,TAILWHIP", "A"),
    P("STUNKY", 21, "STENCH", "ORANBERRY", "JOLLY", "FURYSWIPES,BITE,POISONGAS,SMOKESCREEN", "A", only="nocasual"),
])
X("Ch4 Ebbmouth, the night (160) - the Bereaved on the towpath, double (second)", "HOLLOW_GRUNT_F", "Bereaved", 1, 23,
  "You're not Meridian. Then why are you in our way?", [
    P("BUIZEL", 20, "SWIFTSWIM", "ORANBERRY", "JOLLY", "QUICKATTACK,WATERGUN,BITE,TAILWHIP", "S"),
    P("CROAGUNK", 21, "DRYSKIN", "ORANBERRY", "ADAMANT", "POISONSTING,REVENGE,ASTONISH,TAUNT", "A", only="nocasual"),
])
X("Ch4 Reyes Cellar (166) - the Bereaved packing the cell (first single)", "HOLLOW_GRUNT_M", "Bereaved", 2, 23,
  "Fine. Take the stairs. Take the sacks. Not the wire.", [
    P("CROAGUNK", 21, "DRYSKIN", "ORANBERRY", "ADAMANT", "POISONSTING,REVENGE,ASTONISH,MUDSLAP", "A"),
    P("BASCULIN", 22, "RECKLESS", "ORANBERRY", "ADAMANT", "AQUAJET,BITE,SCARYFACE,FLAIL", "A", only="nocasual"),
])
X("Ch4 Reyes Cellar (166) - the Bereaved packing the cell (second single)", "HOLLOW_GRUNT_F", "Bereaved", 2, 23,
  "He said you were all right. He didn't say you were good.", [
    P("STUNKY", 21, "AFTERMATH", "ORANBERRY", "JOLLY", "FURYSWIPES,ACIDSPRAY,BITE,SMOKESCREEN", "A"),
    P("BUIZEL", 22, "SWIFTSWIM", "ORANBERRY", "JOLLY", "QUICKATTACK,SWIFT,BITE,WATERGUN", "S", only="nocasual"),
])

# ------------------------------------------------------------------------------
# Ch5 Wave 0 rescue (2026-11-23): the Gala raid and the service-lift stair (mapgen/layouts/lumen_interiors.py 186 / 951;
# story/24_SCRIPT_CH5.md). Right after Gym 4 (cap 27), on NEON_GRID. The events skipped these fights while they were
# missing from PBS (mapgen/ruby/012_Lumen.rb).
X("Ch5 Gala raid (186) - Juno as the PC's partner in the tag battle", "RIVAL_JUNO", "Juno", 13, 28,
  "Is it over? Tell me it's over.", [
    P("WHIMSICOTT", 27, "PRANKSTER", "SITRUSBERRY", "TIMID", "LEECHSEED,ENERGYBALL,FAIRYWIND,COTTONGUARD", "S"),
    P("STEENEE", 27, "LEAFGUARD", "EVIOLITE", "ADAMANT", "RAZORLEAF,MAGICALLEAF,RAPIDSPIN,PLAYNICE", "BA", nick="Sweetpea"),
    P("PETILIL", 26, "OWNTEMPO", "ORANBERRY", "MODEST", "GIGADRAIN,MAGICALLEAF,SLEEPPOWDER,LEECHSEED", "S"),
])
X("Ch5 Gala raid (186) - Thistle, second battle (tag with the Pallbearer)", "HOLLOW_THISTLE", "Thistle", 1, 28,
  "...Fine. Take your bows. The vault's already open.", [
    # The weaver again (Bug / Poison and the glassed Phantump), a step up from Briarwick. NEON_GRID: no field tricks
    # for her here; the Pallbearer's Ghosts carry the double.
    P("DUSTOX", 26, "SHIELDDUST", "ORANBERRY", "BOLD", "GUST,STRUGGLEBUG,POISONPOWDER,PSYBEAM", "BS",
      casual={"moves": "GUST,STRUGGLEBUG,CONFUSION,HARDEN"}),
    P("WHIRLIPEDE", 26, "POISONPOINT", "ORANBERRY", "IMPISH", "POISONTAIL,BUGBITE,PROTECT,IRONDEFENSE", "BPD",
      only="nocasual"),
    P("PHANTUMP", 28, "NATURALCURE", "SITRUSBERRY", "ADAMANT", "BRANCHPOKE,ASTONISH,LEECHSEED,WILLOWISP", "HA",
      nick="Lowmarsh", hard={"ab": "HARVEST", "moves": "BRANCHPOKE,SHADOWCLAW,LEECHSEED,WILLOWISP"},
      casual={"moves": "BRANCHPOKE,ASTONISH,LEECHSEED,CONFUSERAY"}),
])
X("Ch5 Gala raid (186) - Hollow Pallbearer (tag with Thistle)", "HOLLOW_GRUNT_M", "Pallbearer", 5, 28,
  "We were told nobody gets hurt.", [
    P("DUSKULL", 25, "LEVITATE", "ORANBERRY", "IMPISH", "SHADOWSNEAK,DISABLE,CONFUSERAY,PAYBACK", "BPD"),
    P("GOLETT", 26, "IRONFIST", "ORANBERRY", "ADAMANT", "SHADOWPUNCH,STOMPINGTANTRUM,DEFENSECURL,CURSE", "BA",
      only="nocasual"),
])
X("Ch5 service lifts (951) - the Bereaved on the stair", "HOLLOW_GRUNT_F", "Bereaved", 5, 28,
  "He said not to hurt anyone. He said it nine times.", [
    P("MISDREAVUS", 25, "LEVITATE", "ORANBERRY", "TIMID", "ASTONISH,CONFUSERAY,MEANLOOK,HEX", "S"),
    P("SHUPPET", 25, "INSOMNIA", "ORANBERRY", "ADAMANT", "SHADOWSNEAK,KNOCKOFF,SCREECH,NIGHTSHADE", "A",
      only="nocasual"),
])
X("Ch5 service lifts (951) - the Bereaved lower down", "HOLLOW_GRUNT_M", "Bereaved", 6, 28,
  "The cheerful one went first. I don't like the cheerful one.", [
    P("YAMASK", 26, "MUMMY", "ORANBERRY", "BOLD", "HEX,WILLOWISP,PROTECT,NIGHTSHADE", "BPD"),
    P("HOUNDOUR", 25, "FLASHFIRE", "ORANBERRY", "JOLLY", "BITE,FIREFANG,ROAR,SMOG", "A", only="nocasual"),
])

# Ch6 the Deep-works (204, :DESERT; story/25_SCRIPT_CH6.md, the :ch6_drillsite choice). Before Gym 5 (cap 31), the
# script's own rosters: the game's first Directorate battle ("Sergeant", Steel / Electric: Magnemite, Pawniard, Klefki,
# Lv 28-30) on :hollow, and a Duneholt Bereaved (Ground / Dark: Sandile, Drilbur, Nickit) on :directorate.
X("Ch6 the Deep-works (204) - Directorate Sergeant, Duneholt (:ch6_drillsite :hollow)", "MERIDIAN_DIRECTORATE", "Sergeant", 6, 31,
  "Stand down? I don't have the paperwork for that.", [
    P("MAGNEMITE", 28, "STURDY", "ORANBERRY", "MODEST", "SPARK,GYROBALL,THUNDERWAVE,SUPERSONIC", "S"),
    P("PAWNIARD", 29, "DEFIANT", "ORANBERRY", "ADAMANT", "METALCLAW,ASSURANCE,SCARYFACE,FURYCUTTER", "A"),
    P("KLEFKI", 30, "PRANKSTER", "SITRUSBERRY", "BOLD", "DRAININGKISS,METALSOUND,SPIKES,ASTONISH", "BPD", only="nocasual"),
])
# Ch7 the Leach Canyons (621, :WASTELAND; story/26_SCRIPT_CH7.md "Escort", only on :ch6_drillsite :hollow): two
# Directorate officers as a DOUBLE (TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Officer", 7, :MERIDIAN_DIRECTORATE,
# "Officer", 77)), Steel / Electric, Lv 31-33, before Gym 6 (cap 35). Map 621 is not built yet.
X("Ch7 the Leach Canyons (621) - Directorate Officer, the Escort double (first)", "MERIDIAN_DIRECTORATE", "Officer", 7, 35,
  "...You'll be in another report.", [
    P("MAGNETON", 32, "STURDY", "ORANBERRY", "MODEST", "SPARK,FLASHCANNON,THUNDERWAVE,SUPERSONIC", "S"),
    P("PAWNIARD", 31, "DEFIANT", "ORANBERRY", "ADAMANT", "METALCLAW,ASSURANCE,SCARYFACE,FURYCUTTER", "A"),
])
X("Ch7 the Leach Canyons (621) - Directorate Officer, the Escort double (second)", "MERIDIAN_DIRECTORATE", "Officer", 77, 35,
  "It was an arrest with good manners.", [
    P("KLEFKI", 32, "PRANKSTER", "SITRUSBERRY", "BOLD", "DRAININGKISS,METALSOUND,FAIRYLOCK,ASTONISH", "BPD"),
    P("ELECTABUZZ", 33, "STATIC", "ORANBERRY", "JOLLY", "THUNDERPUNCH,LOWKICK,LEER,QUICKATTACK", "A", only="nocasual"),
])
X("Ch6 the Deep-works (204) - the Bereaved, Duneholt (:ch6_drillsite :directorate)", "HOLLOW_GRUNT_M", "Bereaved", 7, 31,
  "Go on, then. Put the collars back on.", [
    P("SANDILE", 28, "INTIMIDATE", "ORANBERRY", "JOLLY", "CRUNCH,DIG,SANDTOMB,SCARYFACE", "A"),
    P("DRILBUR", 29, "SANDRUSH", "ORANBERRY", "ADAMANT", "ROCKSLIDE,SLASH,DIG,METALCLAW", "A"),
    P("NICKIT", 30, "UNBURDEN", "SITRUSBERRY", "TIMID", "NIGHTSLASH,NASTYPLOT,SNARL,ASSURANCE", "S", only="nocasual"),
])

X("R16 - Marisol (Grievance) / Ebb Guild exhibition, field :WATER_SURFACE", "LEADER_MARISOL", "Marisol", 90, 90,
  "The tide always comes back. So will I.", [
    # PRISM_ARENA: Drizzle halves the Flame Plate's opening turn; the Splash Plate follows (rounds 7-9) and Swift Swim
    # works with or without the rain.
    P("PELIPPER", 87, "DRIZZLE", "DAMPROCK", "MODEST", "HURRICANE,SCALD,UTURN,ROOST", "BS"),
    P("FLOATZEL", 87, "SWIFTSWIM", "LIFEORB", "ADAMANT", "LIQUIDATION,AQUAJET,ICEPUNCH,BULKUP", "A", casual={"item": "MYSTICWATER"}),
    P("LANTURN", 88, "VOLTABSORB", "LEFTOVERS", "MODEST", "SCALD,THUNDERBOLT,VOLTSWITCH,ICEBEAM", "BS"),
    P("ARAQUANID", 88, "WATERBUBBLE", "SITRUSBERRY", "ADAMANT", "LIQUIDATION,LEECHLIFE,STICKYWEB,MIRRORCOAT", "HA",
      casual={"ab": "WATERABSORB"}),
    P("BARRASKEWDA", 89, "SWIFTSWIM", "CHOICEBAND", "ADAMANT", "LIQUIDATION,CLOSECOMBAT,PSYCHICFANGS,AQUAJET", "A",
      casual={"item": "SITRUSBERRY"}),
    P("GYARADOS", 90, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "WATERFALL,DRAGONDANCE,CRUNCH,ICEFANG", "A", nick="Lucky",
      mega="GYARADOSITE"),
])
X("R16 - Anja (exposed)", "LEADER_ANJA", "Anja", 90, 90, "Ice remembers.",
  relevel(drop_only(promote(warden_mons("Anja"))), [86, 87, 88, 88, 89, 90]))
X("R16 - Rowan, the Gardener (requires ROWAN_ALIVE); sun team", "LEADER_ROWAN", "Rowan", 90, 90,
  "Tend your garden, they told me. ...I think I finally did.", [
    P("SUNFLORA", 86, "SOLARPOWER", "HEATROCK", "MODEST", "SUNNYDAY,SOLARBEAM,EARTHPOWER,SLUDGEBOMB", "S"),
    P("LEAVANNY", 87, "CHLOROPHYLL", "LIFEORB", "JOLLY", "LEAFBLADE,XSCISSOR,KNOCKOFF,SWORDSDANCE", "A", casual={"item": "SITRUSBERRY"}),
    P("ROSERADE", 88, "NATURALCURE", "FOCUSSASH", "TIMID", "LEAFSTORM,SLUDGEBOMB,SHADOWBALL,SPIKES", "S"),
    P("BRELOOM", 88, "TECHNICIAN", "LIFEORB", "JOLLY", "MACHPUNCH,BULLETSEED,ROCKTOMB,SPORE", "A",
      casual={"moves": "MACHPUNCH,BULLETSEED,ROCKTOMB,STUNSPORE", "item": "SITRUSBERRY"}),
    P("SHIFTRY", 89, "CHLOROPHYLL", "LIFEORB", "JOLLY", "LEAFBLADE,KNOCKOFF,SUCKERPUNCH,SWORDSDANCE", "A", casual={"item": "SITRUSBERRY"}),
    P("TREVENANT", 90, "HARVEST", "SITRUSBERRY", "IMPISH", "HORNLEECH,POLTERGEIST,WILLOWISP,LEECHSEED", "BPD", nick="Glasswood"),
])
X("QF - Sigrun (Resonance <= -3, or Isenmar won the war)", "LEADER_SIGRUN", "Sigrun", 92, 92,
  "You'll carry it better than I would have. Go.", relevel(drop_only(promote(warden_mons("Sigrun"))), [88, 89, 90, 90, 91, 92]))
X("QF - Odessa (warm draw)", "LEADER_ODESSA", "Odessa", 92, 92,
  "Tailwinds, flyer. All the way up.",
  relevel(patch(drop_only(promote(warden_mons("Odessa"))), "NOIVERN", moves="HURRICANE,BOOMBURST,DRACOMETEOR,FLAMETHROWER",
                hard={"moves": "HURRICANE,BOOMBURST,DRACOMETEOR,FLAMETHROWER"}), [88, 89, 90, 90, 91, 92]))
X("Final - Brann, stand-in (Valen collapsed)", "LEADER_BRANN", "Brann", 96, 96,
  "He asked me to. Last thing he asked. ...Forge on, then.", relevel(drop_only(promote(warden_mons("Brann"))), [92, 93, 94, 94, 95, 96]))
valen0 = [b for b in BOSSES if b[0] == "CHAMPION_VALEN"][0][4]
vlast = relevel(promote(valen0), [92, 95, 94, 94, 93, 96])
vlast[-1] = dict(vlast[-1], form=2, nick="Order", casual=dict(vlast[-1]["casual"], ab="POWERCONSTRUCT"))
X("Final (Ruin) - Valen, the Last Tuning: Zygarde Complete from bar 1", "CHAMPION_VALEN", "Valen", 1, 96,
  "Then unmake it, and be the last thing it remembers.", vlast)
X("QF - Celestine (\"the wrong key\")", "LEADER_CELESTINE", "Celestine", 92, 92,
  "Wrong key, right door. ...Go on.", relevel(drop_only(promote(warden_mons("Celestine"))), [88, 89, 90, 90, 91, 92]))
X("QF - Kaito (\"Marrowgate's still knocking\")", "LEADER_KAITO", "Kaito", 92, 92,
  "...It still remembers. So do I.", relevel(drop_only(promote(warden_mons("Kaito"))), [88, 89, 90, 90, 91, 92]))
X("QF - Ysolde (Kestrel fallen)", "LEADER_YSOLDE", "Ysolde", 92, 92,
  "Bring him back. Whatever it costs. Promise me.", relevel(drop_only(promote(warden_mons("Ysolde"))), [88, 89, 90, 90, 91, 92]))
X("QF (Ruin) - Archseer Imre Dask of the Veiled Synod; suggested field :INVERSE", "ARCHSEER_DASK", "Imre", 92, 92,
  "Behind, welcome. ...Welcome, behind.", [
    P("BRONZONG", 88, "LEVITATE", "LIGHTCLAY", "RELAXED", "TRICKROOM,REFLECT,LIGHTSCREEN,GYROBALL", "PD", tr=True),
    P("SABLEYE", 89, "PRANKSTER", "LEFTOVERS", "CAREFUL", "WILLOWISP,FOULPLAY,RECOVER,QUASH", "SD",
      hard={"moves": "WILLOWISP,FOULPLAY,RECOVER,KNOCKOFF"}),   # SPINE Rev 21: no ring in the story, so no Mega
    P("ESPEON", 90, "MAGICBOUNCE", "LIFEORB", "TIMID", "PSYCHIC,SHADOWBALL,DAZZLINGGLEAM,CALMMIND", "S", casual={"item": "SITRUSBERRY"}),
    P("UMBREON", 90, "SYNCHRONIZE", "LEFTOVERS", "CALM", "FOULPLAY,WISH,YAWN,PROTECT", "SD"),
    # INVERSE (set by TRAINER_FIELDS): Trick Room lasts 8 turns, Foul Play x1.3, Psyshock x1.2, Magic Bounce +1 Sp. Def.
    # Magical Seed there: +1 Atk, +1 Sp. Atk, -2 Speed - made for Trick Room.
    P("GOTHITELLE", 91, "COMPETITIVE", "MAGICALSEED", "QUIET", "PSYSHOCK,THUNDERBOLT,TRICKROOM,CALMMIND", "BS", tr=True,
      casual={"item": "LEFTOVERS"}),
    # Transition play: Contrary gets +1 Speed on entry here, and Topsy-Turvy (+1 Speed more) rights the world into the
    # Mindscape whenever the inverted chart favours the challenger - and can turn it back again.
    P("MALAMAR", 92, "CONTRARY", "LEFTOVERS", "ADAMANT", "SUPERPOWER,KNOCKOFF,PSYCHOCUT,TOPSYTURVY", "BA", nick="Behind"),
])
X("Exhibition - Pageant Bout (2-vs-1 double with Rook v90): Dorian's half", "LEADER_DORIAN", "Dorian", 90, 90,
  "Encore! ENCORE!", [
    # SPINE Rev 21: the pair's one Mega (Rook has none): Mega Lopunny (Scrappy), the encore's own heartstone.
    P("LOPUNNY", 88, "LIMBER", "SILKSCARF", "JOLLY", "FAKEOUT,RETURN,HIGHJUMPKICK,ICEPUNCH", "A", mega="LOPUNNITE"),
    P("EXPLOUD", 89, "SCRAPPY", "THROATSPRAY", "MODEST", "BOOMBURST,FIREBLAST,FOCUSBLAST,ICEBEAM", "S"),
    # Grand Stage: Synthetic Seed = +1 Speed and Laser Focus; the Taunt costs an all-attack set nothing.
    # The Prima Donna from Gym 1 at full Opening Night power (Relic Song doesn't double-stack on Grand Stage).
    P("MELOETTA", 90, "SERENEGRACE", "THROATSPRAY", "MODEST", "RELICSONG,PSYCHIC,CLOSECOMBAT,HYPERVOICE", "S",
      casual={"item": "SITRUSBERRY"}),
])
X("Exhibition - Pageant Bout (2-vs-1 double with Dorian v90): Rook's half", "LEADER_ROOK", "Rook", 90, 90,
  "Aaand that's a wrap! Clip it, Camera!", [
    P("TOXTRICITY", 88, "PUNKROCK", "THROATSPRAY", "MODEST", "OVERDRIVE,SLUDGEBOMB,BOOMBURST,VOLTSWITCH", "S"),
    P("ELECTIVIRE", 89, "MOTORDRIVE", "LIFEORB", "JOLLY", "WILDCHARGE,ICEPUNCH,CROSSCHOP,EARTHQUAKE", "A", casual={"item": "SITRUSBERRY"}),
    P("ROTOM", 90, "LEVITATE", "LEFTOVERS", "TIMID", "HYDROPUMP,THUNDERBOLT,WILLOWISP,VOLTSWITCH", "S", form=2, nick="Camera"),
])
X("Hijack - Dr. Percival Quent (Voss removed)", "MERIDIAN_QUENT", "Percival", 99, 100,
  "Hee... the numbers were so pretty. So pretty.", [
    # PRISM_ARENA: Heatproof Bronzong sets Trick Room in the quiet rounds and is the one Steel type safe on the Flame
    # Plate's turn (rounds 4-6). Tri Attack is x1.3 on the arena; Magnezone holds the Magical Seed (+1 Sp. Atk, +1 Sp. Def).
    P("BRONZONG", 96, "HEATPROOF", "LEFTOVERS", "RELAXED", "TRICKROOM,GYROBALL,EARTHQUAKE,EXPLOSION", "PD", tr=True),
    P("METAGROSS", 97, "CLEARBODY", "ASSAULTVEST", "ADAMANT", "METEORMASH,ZENHEADBUTT,EARTHQUAKE,BULLETPUNCH", "HA",
      mega="METAGROSSITE"),
    P("JIRACHI", 97, "SERENEGRACE", "LEFTOVERS", "JOLLY", "IRONHEAD,ZENHEADBUTT,UTURN,FIREPUNCH", "A"),
    P("PORYGONZ", 98, "ADAPTABILITY", "CHOICESPECS", "TIMID", "TRIATTACK,DARKPULSE,ICEBEAM,THUNDERBOLT", "S", casual={"item": "SITRUSBERRY"}),
    P("MAGNEZONE", 99, "MAGNETPULL", "MAGICALSEED", "MODEST", "THUNDERBOLT,FLASHCANNON,VOLTSWITCH,BODYPRESS", "BS",
      casual={"item": "SITRUSBERRY"}),
    P("SILVALLY", 100, "RKSSYSTEM", "STEELMEMORY", "JOLLY", "MULTIATTACK,PARTINGSHOT,FLAMECHARGE,SWORDSDANCE", "A",
      form=8, nick="NULL", casual={"moves": "MULTIATTACK,CRUSHCLAW,FLAMECHARGE,SCARYFACE"}),
])
X("Hijack (Ruin) - Gilded King Aurelius, the Gilded Reflection", "GILDED_AURELIUS", "Aurelius", 0, 100,
  "Ha...! Magnificent! Three hundred years, and at last a challenger. Go—end the sky.", [
    # The Gilded King (Gemini rework 2026-11-23, Path B "Aurelius"; type GILDED_AURELIUS, art AURELIUS).
    # PRISM_ARENA "running Inverse" (story/12_RUIN_ROUTE; the event layers the inverted chart). Reviewed for it: under the
    # inverted chart Fighting and Ghost hit what they could not touch before (No Guard Dynamic Punch into Ghosts,
    # Close Combat into Psychic / Fairy / Flying, Poltergeist into Normal and Dark), and Kyogre + Groudon share one team
    # on purpose: the "Year of Two Weathers". Regigigas keeps Slow Start and Protect.
    # Treasury nicknames: Sunguard (the original of Voss's "Gilder"), Regalia (the royal blade), Deluge and Sunder (the
    # Year of Two Weathers), Colossus (the bound titan), Gilt (the treasury).
    P("GOLURK", 97, "NOGUARD", "LIFEORB", "ADAMANT", "DYNAMICPUNCH,EARTHQUAKE,POLTERGEIST,STONEEDGE", "HA", nick="Sunguard",
      casual={"item": "SITRUSBERRY"}),
    P("AEGISLASH", 97, "STANCECHANGE", "WEAKNESSPOLICY", "QUIET", "KINGSSHIELD,SHADOWBALL,CLOSECOMBAT,SHADOWSNEAK", "BS",
      nick="Regalia"),
    P("KYOGRE", 98, "DRIZZLE", "CHOICESPECS", "MODEST", "WATERSPOUT,ORIGINPULSE,ICEBEAM,THUNDER", "S", nick="Deluge",
      casual={"item": "LEFTOVERS"}),
    P("GROUDON", 98, "DROUGHT", "LIFEORB", "ADAMANT", "PRECIPICEBLADES,STONEEDGE,FIREPUNCH,SWORDSDANCE", "A", nick="Sunder",
      casual={"item": "LEFTOVERS"}),
    P("REGIGIGAS", 99, "SLOWSTART", "LEFTOVERS", "ADAMANT", "CRUSHGRIP,KNOCKOFF,DRAINPUNCH,PROTECT", "HA", nick="Colossus"),
    # Magical Seed on the arena (+1 Sp. Atk, +1 Sp. Def) with Nasty Plot instead of being locked by Specs: the chart
    # flips under him, so he needs to change moves.
    P("GHOLDENGO", 100, "GOODASGOLD", "MAGICALSEED", "TIMID", "MAKEITRAIN,SHADOWBALL,FOCUSBLAST,NASTYPLOT", "S", nick="Gilt",
      casual={"item": "LEFTOVERS"}, hard={"item": "CHOICESPECS", "moves": "MAKEITRAIN,SHADOWBALL,FOCUSBLAST,TRICK"}),
])
X("Exhibition - Morwen's Echo (Night of Masques, Crownhaven Cathedral lantern)", "ECHO_MORWEN", "Morwen", 90, 90,
  "...Tell him I'm proud. Tell him I'm sorry. In that order.", [
    P("SPIRITOMB", 86, "INFILTRATOR", "LEFTOVERS", "CAREFUL", "FOULPLAY,SHADOWSNEAK,WILLOWISP,PAINSPLIT", "SD"),
    P("DUSKNOIR", 87, "FRISK", "LEFTOVERS", "IMPISH", "POLTERGEIST,SHADOWSNEAK,EARTHQUAKE,TRICKROOM", "BPD"),
    P("JELLICENT", 88, "CURSEDBODY", "LEFTOVERS", "BOLD", "SCALD,SHADOWBALL,WILLOWISP,RECOVER", "BPD"),
    # HOLLOW_CATHEDRAL (set by TRAINER_FIELDS). Last Respects is a Ghost rite: it re-haunts a consecrated nave.
    P("HOUNDSTONE", 88, "FLUFFY", "LIFEORB", "ADAMANT", "LASTRESPECTS,PLAYROUGH,BODYPRESS,WILLOWISP", "HA", casual={"item": "SITRUSBERRY"}),
    P("GENGAR", 89, "CURSEDBODY", "LIFEORB", "TIMID", "SHADOWBALL,SLUDGEBOMB,FOCUSBLAST,PERISHSONG", "S",
      casual={"item": "SITRUSBERRY", "moves": "SHADOWBALL,SLUDGEBOMB,FOCUSBLAST,WILLOWISP"}),
    P("CHANDELURE", 90, "FLASHFIRE", "CHOICESPECS", "TIMID", "SHADOWBALL,FIREBLAST,ENERGYBALL,TRICK", "S", nick="Lantern",
      casual={"item": "SPELLTAG", "moves": "SHADOWBALL,FLAMETHROWER,ENERGYBALL,CALMMIND"}),
])
# Ch21 tag foes (versions 21), aces 97
X("Ch21 tag foe - Sabine Kroll", "MERIDIAN_KROLL", "Sabine", 21, 97, "Nothing personal. It never is.", [
    P("OBSTAGOON", 95, "GUTS", "FLAMEORB", "ADAMANT", "OBSTRUCT,KNOCKOFF,FACADE,CLOSECOMBAT", "A", casual={"item": "SITRUSBERRY"}),
    # Tag double on the PRISM_ARENA: Protect on the frail hitters, Obstruct on the lead.
    P("SHARPEDO", 96, "SPEEDBOOST", "LIFEORB", "ADAMANT", "CRUNCH,LIQUIDATION,ICEFANG,PROTECT", "A", mega="SHARPEDONITE"),
    P("KINGAMBIT", 97, "SUPREMEOVERLORD", "BLACKGLASSES", "ADAMANT", "KOWTOWCLEAVE,IRONHEAD,SUCKERPUNCH,SWORDSDANCE", "HA"),
])
X("Ch21 tag foe - Director Helene Marchetti", "MERIDIAN_MARCHETTI", "Helene", 21, 97, "Directorate, stand down. ...That's an order.", [
    P("MABOSSTIFF", 95, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "CRUNCH,PLAYROUGH,PSYCHICFANGS,WILDCHARGE", "BA"),
    # Double Intimidate lead (Mega Manectric's own); Corviknight's Tailwind for the pair.
    P("MANECTRIC", 96, "LIGHTNINGROD", "SITRUSBERRY", "TIMID", "THUNDERBOLT,FLAMETHROWER,SNARL,PROTECT", "S", mega="MANECTITE"),
    P("CORVIKNIGHT", 97, "MIRRORARMOR", "LEFTOVERS", "IMPISH", "BRAVEBIRD,BODYPRESS,TAILWIND,ROOST", "BPD"),
])
X("Ch21 tag foe - Dr. Percival Quent", "MERIDIAN_QUENT", "Percival", 21, 97, "Data! Glorious data! Do it again!", [
    # Heatproof for the Flame Plate's turn; Trick Room for the pair; Tri Attack x1.3 on the arena.
    P("BRONZONG", 95, "HEATPROOF", "LEFTOVERS", "RELAXED", "TRICKROOM,GYROBALL,PSYCHIC,PROTECT", "PD", tr=True),
    P("METAGROSS", 96, "CLEARBODY", "LIFEORB", "ADAMANT", "METEORMASH,ZENHEADBUTT,ROCKSLIDE,BULLETPUNCH", "HA", mega="METAGROSSITE"),
    P("PORYGONZ", 97, "ADAPTABILITY", "LIFEORB", "TIMID", "TRIATTACK,DARKPULSE,ICEBEAM,PROTECT", "S", casual={"item": "SITRUSBERRY"}),
])
X("Ch21 tag foe - Directorate Captain (when Marchetti is turned)", "MERIDIAN_DIRECTORATE", "Captain", 21, 97, "For the Concord.", [
    P("ALAKAZAM", 95, "MAGICGUARD", "LIFEORB", "TIMID", "PSYCHIC,FOCUSBLAST,DAZZLINGGLEAM,PROTECT", "S", casual={"item": "SITRUSBERRY"}),
    P("SCIZOR", 96, "TECHNICIAN", "LIFEORB", "ADAMANT", "BULLETPUNCH,UTURN,KNOCKOFF,SWORDSDANCE", "HA", mega="SCIZORITE"),
    P("MAGNEZONE", 97, "MAGNETPULL", "CHOICESPECS", "MODEST", "THUNDERBOLT,FLASHCANNON,VOLTSWITCH,BODYPRESS", "BS", casual={"item": "SITRUSBERRY"}),
])
# Ruin Route Gyms 15-18 (version 1): harder (Hard sets on Standard) with different leads
X("Ruin Gym 15 - Magnus on :FACTORY -> :SCRAPYARD turn one", "LEADER_MAGNUS", "Magnus", 1, 71,
  "You came here to break it. So did I, once.",
  # He breaks it himself: the lead's Explosion (x1.3 on the Factory, x1.3 transform strike) leaves a Scrapyard, and
  # Klinklang's Wild Charge / Magnet Rise can restart the line later (Shift Gear fails among the rust until then).
  patch(drop_only(promote(warden_mons("Magnus"))), "FERROTHORN", moves="EXPLOSION,GYROBALL,POWERWHIP,LEECHSEED", item="OCCABERRY"))
X("Ruin Gym 16 - Nyx, illusion DOUBLE battle on :NEW_MOON with Inverse matchups", "LEADER_NYX", "Nyx", 1, 75,
  "Three hundred years of keeping secrets. Let's spend them.", drop_only(promote(warden_mons("Nyx"), lead=1)))
X("Ruin Gym 17 - Celestine on :FAIRY_TALE (refuses the badge)", "LEADER_CELESTINE", "Celestine", 1, 80,
  "Every tale has a verse of none. You found it.", drop_only(promote(warden_mons("Celestine"), lead=3)))
_sig = drop_only(promote(warden_mons("Sigrun"), lead=3))
_sig = [dict(m, nat=("JOLLY" if m["nat"] in ("ADAMANT", "IMPISH", "NAIVE") else "TIMID" if m["nat"] in ("MODEST", "QUIET") else m["nat"])) for m in _sig]
X("Ruin Gym 18 - Sigrun on :DRAGONS_DEN, every Pokemon a step faster", "LEADER_SIGRUN", "Sigrun", 1, 85,
  "Dragons don't let anything end quietly.", _sig)
X("Ruin R1 - the Reflection (fallback only; Core mirrors $player.party at battle start)", "REFLECTION", "???", 0, 85,
  "...", [
    P("DITTO", 85, "IMPOSTER", "CHOICESCARF", "JOLLY", "TRANSFORM", "HS"),
    P("DITTO", 85, "IMPOSTER", "FOCUSSASH", "JOLLY", "TRANSFORM", "HS"),
    P("DITTO", 85, "IMPOSTER", "LEFTOVERS", "JOLLY", "TRANSFORM", "HS"),
])

# ------------------------------------------------------------------------------
# STORY ADMINS, THE MOURNER, THE EEVEE OCTAVE, WAR SOLDIERS (round 2; design/TRAINER_FIELD_PLAYBOOK.md 6-8)
# Named admins count rematches from 0. Fields: design/FIELD_DEFAULTS.yaml exceptions.trainers unless the map default fits.
# ------------------------------------------------------------------------------
STORY = []  # (note, ttype, name, base_version, cap, lose, mons, nobag)
def S(note, tt, nm, v, cap, lose, mons, nobag=False):
    STORY.append((note, tt, nm, v, cap, lose, mons, nobag))

# --- Ch7: Brother Wick, drowned chapel at the Weeping Fen (HOLLOW_CATHEDRAL) --------------------------------------
S("Ch7 - Brother Wick, drowned chapel (field :HOLLOW_CATHEDRAL). He consecrates it: three holy acts (Heal Bell, Dazzling Gleam) "
  "make hymns x1.3 and holy moves x1.5, and weaken the Ghosts the player brought for a Ghost fight.",
  "HOLLOW_WICK", "Wick", 0, 35, "Nobody bleeds three hundred years from a gift, child. ...Sit. I'll tell you the rest.", [
    # The chapel bell: Heal Bell is a holy act (it counts even with nothing to cure); Echoed Voice is a hymn.
    P("CHIMECHO", 33, "LEVITATE", "SITRUSBERRY", "CALM", "HEALBELL,ECHOEDVOICE,EXTRASENSORY,YAWN", "SD",
      casual={"moves": "HEALBELL,ECHOEDVOICE,CONFUSION,YAWN"}, hard={"moves": "HEALBELL,HYPERVOICE,EXTRASENSORY,YAWN"}),
    P("BRONZONG", 33, "LEVITATE", "SITRUSBERRY", "RELAXED", "GYROBALL,EXTRASENSORY,CONFUSERAY,SAFEGUARD", "PD",
      only="nocasual", hard={"moves": "GYROBALL,EXTRASENSORY,CONFUSERAY,TRICKROOM"}, tr=True),
    # Dazzling Gleam is the third holy act and is x1.5 x1.2 once the nave is consecrated.
    P("MUSHARNA", 34, "FOREWARN", "SITRUSBERRY", "BOLD", "DAZZLINGGLEAM,PSYBEAM,MOONLIGHT,YAWN", "BPD"),
    # Round 4: Gardevoir joins on Standard (a typical six won 98% against four).
    P("GARDEVOIR", 34, "SYNCHRONIZE", "SITRUSBERRY", "MODEST", "DAZZLINGGLEAM,PSYCHIC,HEALPULSE,CALMMIND", "S", only="nocasual"),
    # "Sexton": Night Shade is x1.5 in the haunted nave, Will-O-Wisp never misses. He fights to hold, not to win.
    P("DUSCLOPS", 35, "PRESSURE", "EVIOLITE", "IMPISH", "NIGHTSHADE,SHADOWSNEAK,WILLOWISP,PAINSPLIT", "BPD",
      nick="Sexton", casual={"item": "SITRUSBERRY"}),
])
# --- Ch8: Dr. Quent, Cindervault caldera (VOLCANIC -> he damps it) ------------------------------------------------
S("Ch8 - Dr. Percival Quent at the caldera taps (field :VOLCANIC). Transition play: his Rain Dances are the 'dampers' - rain "
  "quenches the field to Cinderglass at once, where rain-form Castform rides the geysers and Thunder never misses.",
  "MERIDIAN_QUENT", "Percival", 0, 39, "Fascinating! You broke it. Do you know what that costs per hour?", [
    # Heatproof is safe from the lava rain and the geysers.
    P("BRONZONG", 37, "HEATPROOF", "DAMPROCK", "RELAXED", "RAINDANCE,GYROBALL,EXTRASENSORY,CONFUSERAY", "PD", tr=True,
      casual={"item": "SITRUSBERRY"}),
    P("MAGNETON", 37, "STURDY", "EVIOLITE", "MODEST", "THUNDER,FLASHCANNON,THUNDERWAVE,RAINDANCE", "BS",
      casual={"moves": "SPARK,FLASHCANNON,THUNDERWAVE,SCREECH", "item": "SITRUSBERRY"}),
    # The weather probe: Forecast makes it a Water type in rain (it rides the Cinderglass geysers: +1 Speed).
    P("CASTFORM", 38, "FORECAST", "SITRUSBERRY", "MODEST", "RAINDANCE,WEATHERBALL,THUNDER,ICEBEAM", "S", only="nocasual"),
    # Round 4: Rotom-Wash joins on Standard (typical 80% against four).
    P("ROTOM", 38, "LEVITATE", "SITRUSBERRY", "MODEST", "HYDROPUMP,THUNDER,RAINDANCE,HEX", "S", form=2, only="nocasual"),
    P("PORYGON2", 39, "DOWNLOAD", "EVIOLITE", "MODEST", "TRIATTACK,ICEBEAM,THUNDERBOLT,RECOVER", "BS",
      nick="Probe", casual={"item": "SITRUSBERRY", "moves": "TRIATTACK,ICEBEAM,THUNDERBOLT,CONVERSION"}),
])
# --- Ch9: Ironreach. Tag battle Sable + Hammer Captain Brisk, then the Mourner -----------------------------------
S("Ch9 - Sable, tag DOUBLE with Hammer Captain Brisk vs player + Kestrel (field :COLOSSEUM). Transition play: the Hammer "
  "brings the roof down - three quakes drop the pit into a Cave (x1.3 strike), where Ground moves reach Kestrel's Staraptor.",
  "HOLLOW_SABLE", "Sable", 0, 43, "Light for everyone, right? ...Oops. Wrong mask.", [
    P("SKUNTANK", 41, "AFTERMATH", "SITRUSBERRY", "ADAMANT", "NIGHTSLASH,POISONJAB,SUCKERPUNCH,PROTECT", "BA"),
    # Dry Skin; Drain Punch is a punch (x1.2) and Fake Out opens the double.
    P("TOXICROAK", 42, "DRYSKIN", "BLACKSLUDGE", "JOLLY", "FAKEOUT,DRAINPUNCH,SUCKERPUNCH,BULLDOZE", "A",
      hard={"moves": "FAKEOUT,DRAINPUNCH,SUCKERPUNCH,EARTHQUAKE", "item": "LIFEORB"}),
    # Battle Armor: +1 Defense on entry here. Fell Stinger is x2 in the pit and a knockout feeds the crowd too.
    P("DRAPION", 43, "BATTLEARMOR", "SCOPELENS", "ADAMANT", "KNOCKOFF,CROSSPOISON,EARTHQUAKE,FELLSTINGER", "A",
      casual={"moves": "KNOCKOFF,CROSSPOISON,BULLDOZE,PROTECT"}),
])
S("Ch9 - Sable's rearguard of one at the Reliquary's service lift (`:chase_sable`, field :CAVE after the roof-fall). "
  "Can't be fled. Sniper + Scope Lens on the high-crit moves.",
  "HOLLOW_SABLE", "Sable", 1, 43, "Keep it, then. It only plays one song.", [
    P("DRAPION", 43, "SNIPER", "SCOPELENS", "ADAMANT", "NIGHTSLASH,CROSSPOISON,EARTHQUAKE,KNOCKOFF", "A",
      casual={"ab": "BATTLEARMOR", "moves": "NIGHTSLASH,CROSSPOISON,BULLDOZE,PROTECT"}),
])
S("Ch9 - Hammer Captain Brisk, Sable's tag partner (field :COLOSSEUM). Bulldoze counts toward the cave-in and slows both foes.",
  "HOLLOW_ADMIN", "Brisk", 0, 43, "Until they listen! ...They're not listening.", [
    P("MIGHTYENA", 40, "MOXIE", "SITRUSBERRY", "JOLLY", "CRUNCH,FIREFANG,SUCKERPUNCH,SNARL", "A"),
    P("BANETTE", 41, "CURSEDBODY", "SPELLTAG", "ADAMANT", "SHADOWCLAW,KNOCKOFF,WILLOWISP,SHADOWSNEAK", "A", only="nocasual"),
    P("SCOLIPEDE", 42, "POISONPOINT", "SITRUSBERRY", "JOLLY", "POISONTAIL,BULLDOZE,ROCKSLIDE,PROTECT", "A",
      hard={"ab": "SPEEDBOOST", "moves": "POISONJAB,BULLDOZE,MEGAHORN,PROTECT"}),
])
S("Ch9 - the Mourner in the reliquary (field :COLOSSEUM). He fights defensively ('get BACK'): Protect and Spiky Shield also "
  "calm a Frenzy. Trevenant is the multi-bar boss (Prismfall Bosses config still to be written: :MOURNER_TREVENANT).",
  "HOLLOW_MOURNER", "Mourner", 0, 43, "Not now - you don't understand - get BACK!", [
    # Round 4: four on Standard (Gourgeist joins), a level up: the masked leader of the Hollow lost 68% of the time to a
    # typical six with three.
    P("SHIFTRY", 42, "CHLOROPHYLL", "SITRUSBERRY", "JOLLY", "FAKEOUT,LEAFBLADE,SUCKERPUNCH,PROTECT", "A",
      hard={"item": "FOCUSSASH", "moves": "FAKEOUT,LEAFBLADE,SUCKERPUNCH,TAILWIND"}),
    # Payback x1.3 in the pit (he hits back, never first); Spiky Shield is his wall.
    P("CACTURNE", 42, "WATERABSORB", "SITRUSBERRY", "ADAMANT", "SPIKYSHIELD,PAYBACK,SEEDBOMB,LEECHSEED", "BA", only="nocasual"),
    P("GOURGEIST", 42, "FRISK", "LEFTOVERS", "IMPISH", "SEEDBOMB,SHADOWSNEAK,WILLOWISP,LEECHSEED", "BPD", only="nocasual"),
    # The Phantump he showed Juno in Ch1. Harvest regrows the Sitrus; the same Pokemon is Rowan's Festival ace.
    P("TREVENANT", 43, "HARVEST", "SITRUSBERRY", "IMPISH", "HORNLEECH,SHADOWCLAW,WILLOWISP,PROTECT", "BPD",
      nick="Glasswood", casual={"ab": "NATURALCURE"}, hard={"moves": "HORNLEECH,PHANTOMFORCE,WILLOWISP,PROTECT"}),
])
# --- Ch12-17: the Directorate, Kroll unmasked, Quent again -------------------------------------------------------
S("Ch12 - Director Marchetti on Skyreach's sorting-hall catwalks (field :STORMFRONT). Electric x1.3 for the guard dogs; "
  "Thunder never misses; Tailwind lasts 6 turns. No transition play: she holds a position, she doesn't remake it.",
  "MERIDIAN_MARCHETTI", "Helene", 0, 55, "You're not under arrest. You're under protection. Learn the difference.", [
    P("MABOSSTIFF", 53, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "CRUNCH,WILDCHARGE,PLAYROUGH,ROAR", "BA", only="nocasual"),
    # Lightning Rod takes the Electric answer aimed at Corviknight. SPINE Rev 21: Mega Manectric (Intimidate), on a
    # Directorate-issue Resonance band.
    # Round 4: Thunderbolt on Standard (a sure-hit Thunder on the Stormfront was 41 of 137 knockouts); Hard keeps Thunder.
    P("MANECTRIC", 54, "LIGHTNINGROD", "MAGNET", "TIMID", "THUNDERBOLT,FLAMETHROWER,SNARL,VOLTSWITCH", "S", mega="MANECTITE",
      hard={"moves": "THUNDER,FLAMETHROWER,SNARL,VOLTSWITCH"}),
    P("ARCANINE", 54, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "FLAREBLITZ,WILDCHARGE,EXTREMESPEED,CRUNCH", "A",
      casual={"moves": "FIREFANG,WILDCHARGE,EXTREMESPEED,CRUNCH"}),
    P("MAGNEZONE", 54, "STURDY", "AIRBALLOON", "MODEST", "THUNDER,FLASHCANNON,VOLTSWITCH,THUNDERWAVE", "BS", only="hard"),
    P("CORVIKNIGHT", 55, "MIRRORARMOR", "LEFTOVERS", "IMPISH", "BRAVEBIRD,IRONHEAD,TAILWIND,ROOST", "BPD"),
])
S("Ch13 - Sabine Kroll, unmasked at the Lucent tribunal (field :MINDSCAPE). Stage play: three Dark attacks curdle Ilsa's "
  "dream into a Nightmare (Dark x1.5, her Dark types heal 1/16 a turn, Fairy x0.8).",
  "MERIDIAN_KROLL", "Sabine", 0, 59, "Special Accounts thanks you for your testimony.", [
    # SPINE Rev 21: Special Accounts' shark. Mega Sharpedo (Strong Jaw; Speed Boost before it) replaces Skuntank; Crunch
    # counts toward the Nightmare.
    P("SHARPEDO", 57, "SPEEDBOOST", "LIFEORB", "ADAMANT", "CRUNCH,WATERFALL,ICEFANG,PROTECT", "A", mega="SHARPEDONITE",
      hard={"moves": "CRUNCH,WATERFALL,PSYCHICFANGS,PROTECT"}),
    P("TOXICROAK", 57, "DRYSKIN", "LIFEORB", "JOLLY", "DRAINPUNCH,GUNKSHOT,SUCKERPUNCH,SWORDSDANCE", "A", only="nocasual"),
    P("CRAWDAUNT", 58, "ADAPTABILITY", "SITRUSBERRY", "ADAMANT", "CRABHAMMER,KNOCKOFF,AQUAJET,SWORDSDANCE", "A", only="hard"),
    P("HONCHKROW", 58, "SUPERLUCK", "SCOPELENS", "ADAMANT", "NIGHTSLASH,BRAVEBIRD,SUCKERPUNCH,ROOST", "A"),
    P("DRAPION", 59, "SNIPER", "BLACKGLASSES", "JOLLY", "KNOCKOFF,CROSSPOISON,EARTHQUAKE,SWORDSDANCE", "A",
      casual={"moves": "KNOCKOFF,CROSSPOISON,EARTHQUAKE,TOXICSPIKES"}),
])
S("Ch14 - Marchetti in the Darkglass gallery (field :DARK_CRYSTAL; she shot the lamps out). Dark x1.5, Dark contact moves +1 "
  "crit, the player aims at x0.9. Transition play: if the cavern is relit, one Dark Pulse darkens it again (x1.3 strike).",
  "MERIDIAN_MARCHETTI", "Helene", 1, 63, "Lights. ...Someone get the lights.", [
    # SPINE Rev 21: Mega Houndoom (Solar Power; Dark Pulse x1.5 in the dark). The PC has had a ring for a few hours:
    # the first fight where both sides can Mega.
    P("HOUNDOOM", 61, "FLASHFIRE", "MAGICALSEED", "TIMID", "DARKPULSE,FLAMETHROWER,SLUDGEBOMB,NASTYPLOT", "S",
      mega="HOUNDOOMINITE"),
    P("ARCANINE", 62, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "FLAREBLITZ,CRUNCH,EXTREMESPEED,WILDCHARGE", "A", only="nocasual"),
    P("KINGAMBIT", 62, "DEFIANT", "BLACKGLASSES", "ADAMANT", "KOWTOWCLEAVE,IRONHEAD,SUCKERPUNCH,SWORDSDANCE", "HA", only="hard"),
    P("CORVIKNIGHT", 62, "MIRRORARMOR", "LEFTOVERS", "IMPISH", "BRAVEBIRD,BODYPRESS,BULKUP,ROOST", "BPD"),
    P("MABOSSTIFF", 63, "INTIMIDATE", "BLACKGLASSES", "ADAMANT", "CRUNCH,JAWLOCK,PLAYROUGH,PSYCHICFANGS", "BA",
      casual={"item": "SITRUSBERRY"}),
])
# --- Ch14: the Cragholm raid, the lift-shaft tag (story/33_SCRIPT_CH14.md "Thistle holds"; mapgen/layouts/story_ch14.py,
# 363 the shaft-head). TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Pruitt", :MERIDIAN_DIRECTORATE, "Vance") with
# pbRegisterPartner(:HOLLOW_THISTLE, "Thistle", 14), field :CAVE. After Gym 13 (cap 67); the script's Lv 62-63.
S("Ch14 - Officer Pruitt at the Cragholm shaft-head, first of the lift-cage pair (double with Vance vs the PC + Thistle; "
  "field :CAVE). The hounds: Intimidate twice, Sucker Punch and Extreme Speed for the slow web.",
  "MERIDIAN_DIRECTORATE", "Pruitt", 0, 67, "Cage is stuck. ...Somebody cut the guide-rope.", [
    P("MIGHTYENA", 62, "INTIMIDATE", "SITRUSBERRY", "JOLLY", "CRUNCH,PLAYROUGH,SUCKERPUNCH,ICEFANG", "A"),
    P("ARCANINE", 63, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "FLAREBLITZ,EXTREMESPEED,WILDCHARGE,CRUNCH", "A",
      casual={"moves": "FLAMETHROWER,EXTREMESPEED,WILDCHARGE,CRUNCH"}),
])
S("Ch14 - Officer Vance at the Cragholm shaft-head, second of the lift-cage pair (double with Pruitt; field :CAVE). The "
  "steel: Magnezone's Flash Cannon for the Rock types, Corviknight's Bulk Up behind Mirror Armor (the Intimidates bounce).",
  "MERIDIAN_DIRECTORATE", "Vance", 0, 67, "Note it. Hollow insurgent, one; challenger, one. Note it.", [
    P("MAGNEZONE", 62, "STURDY", "SITRUSBERRY", "MODEST", "THUNDERBOLT,FLASHCANNON,VOLTSWITCH,PROTECT", "S"),
    P("CORVIKNIGHT", 63, "MIRRORARMOR", "LEFTOVERS", "IMPISH", "BRAVEBIRD,IRONHEAD,BULKUP,ROOST", "BPD",
      casual={"moves": "BRAVEBIRD,IRONHEAD,BULKUP,PROTECT"}),
])
# GO_WILLING, rebuilt 2026-12-06 (363, Quent's "medical"): the PC sat down, then got up. Quent's two orderlies, a double
# against the PC alone. It must be WON to walk away: a loss is the game over (setBattleRule("canLose")). Containment:
# paralysis from both sides, Hypnosis, Mean Look. Cap 67, the raid's Lv 62-63.
S("Ch14 - Orderly Kemp, Quent's first orderly (double with Sayle vs the PC alone; GO_WILLING if lost). Magic Guard "
  "Reuniclus and a Hypnosis Bronzong: the examination table.",
  "MERIDIAN_DIRECTORATE", "Kemp", 0, 67, "Doctor, it's off the table. ...Doctor?", [
    P("REUNICLUS", 62, "MAGICGUARD", "SITRUSBERRY", "BOLD", "PSYCHIC,FOCUSBLAST,RECOVER,THUNDERWAVE", "BS",
      hard={"item": "LIFEORB"}, casual={"moves": "PSYSHOCK,FOCUSBLAST,RECOVER,THUNDERWAVE"}),
    P("BRONZONG", 63, "LEVITATE", "SITRUSBERRY", "RELAXED", "GYROBALL,PSYCHIC,HYPNOSIS,PROTECT", "PD",
      hard={"item": "LEFTOVERS"}, casual={"moves": "GYROBALL,EXTRASENSORY,CONFUSERAY,PROTECT"}),
], nobag=True)
S("Ch14 - Orderly Sayle, Quent's second orderly (double with Kemp; GO_WILLING if lost). The locks: Prankster Thunder "
  "Wave, and a Dusknoir whose Mean Look keeps the patient in the room.",
  "MERIDIAN_DIRECTORATE", "Sayle", 0, 67, "It signed nothing. We can't hold what signed nothing.", [
    P("KLEFKI", 62, "PRANKSTER", "SITRUSBERRY", "BOLD", "THUNDERWAVE,FOULPLAY,DAZZLINGGLEAM,REFLECT", "BPD",
      hard={"item": "LIGHTCLAY", "moves": "THUNDERWAVE,FOULPLAY,DAZZLINGGLEAM,LIGHTSCREEN"}),
    P("DUSKNOIR", 63, "PRESSURE", "SITRUSBERRY", "ADAMANT", "SHADOWPUNCH,ICEPUNCH,WILLOWISP,MEANLOOK", "HA",
      casual={"moves": "SHADOWPUNCH,ICEPUNCH,WILLOWISP,PROTECT"}),
], nobag=True)
S("Ch14 partner - Thistle beside the PC at the Cragholm shaft-head (version 14; field :CAVE). She fights with the field: "
  "Sticky Web on the shaft-head slows both cages' hounds; Tsareena's Queenly Majesty stops their Sucker Punch and "
  "Extreme Speed; Leavanny's Swords Dance behind the web.",
  "HOLLOW_THISTLE", "Thistle", 14, 67, "I know where a thread will fall.", [
    P("ARIADOS", 61, "INSOMNIA", "FOCUSSASH", "ADAMANT", "STICKYWEB,MEGAHORN,POISONJAB,SUCKERPUNCH", "A"),
    P("TSAREENA", 62, "QUEENLYMAJESTY", "SITRUSBERRY", "JOLLY", "POWERWHIP,HIGHJUMPKICK,TRIPLEAXEL,UTURN", "A"),
    P("LEAVANNY", 63, "SWARM", "LIFEORB", "JOLLY", "LEAFBLADE,XSCISSOR,POISONJAB,SWORDSDANCE", "A"),
], nobag="partner")
# --- Ch15: War 2, the Steamline patrol, and War 3, the cage guard (story/34_SCRIPT_CH15.md; mapgen/layouts/story_ch15.py,
# 925 / 928; mapgen/ruby/027_Gravenmoor.rb pfm_ch15_patrol / pfm_ch15_cage). The patrol is before Gym 14 (cap 67; the
# script's Lv 64-65), the cage after it (cap 71; Lv 67). Both on :BLEED.
S("Ch15 - Rider Torvald, first of the Ashkaar dragon patrol on the Steamline (double with Rider Esk; field :BLEED). The "
  "landing: Dragonite's Multiscale takes the first hit, Garchomp's Earthquake spares his own flyer.",
  "ASHKAAR_OFFICER", "Rider Torvald", 0, 67, "The Dominar will hear of this.", [
    P("DRAGONITE", 64, "MULTISCALE", "SITRUSBERRY", "ADAMANT", "DRAGONCLAW,EXTREMESPEED,FIREPUNCH,ROOST", "A",
      casual={"moves": "DRAGONCLAW,AERIALACE,FIREPUNCH,ROOST"}),
    P("GARCHOMP", 65, "ROUGHSKIN", "SITRUSBERRY", "JOLLY", "EARTHQUAKE,DRAGONCLAW,ROCKSLIDE,PROTECT", "A",
      casual={"moves": "DIG,DRAGONCLAW,ROCKSLIDE,PROTECT"}),
], nobag=True)
S("Ch15 - Rider Esk, second of the Ashkaar dragon patrol on the Steamline (double with Rider Torvald; field :BLEED). "
  "Intimidate on the landing; Haxorus's Mold Breaker Earthquake does not spare a Levitator.",
  "ASHKAAR_SOLDIER", "Rider Esk", 0, 67, "Milk. We were sent out for milk.", [
    P("SALAMENCE", 64, "INTIMIDATE", "SITRUSBERRY", "NAIVE", "DRAGONCLAW,FLAMETHROWER,AERIALACE,PROTECT", "MX"),
    P("HAXORUS", 65, "MOLDBREAKER", "SITRUSBERRY", "ADAMANT", "DRAGONCLAW,EARTHQUAKE,POISONJAB,DRAGONDANCE", "A",
      casual={"moves": "DRAGONCLAW,BULLDOZE,POISONJAB,SCARYFACE"}),
], nobag=True)
S("Ch15 - Cage-Warden Hesk, the night guard at Anja's cage in the Command Pavilion (:war_prisoner :free; single, field "
  ":BLEED). Awake when the camp is not: Hydreigon leads, Tyranitar's sand closes.",
  "ASHKAAR_OFFICER", "Cage-Warden Hesk", 0, 71, "...She counted my steps. Every night. I never knew why.", [
    P("HYDREIGON", 66, "LEVITATE", "SITRUSBERRY", "MODEST", "DARKPULSE,DRAGONPULSE,FLAMETHROWER,UTURN", "S"),
    P("KOMMOO", 66, "BULLETPROOF", "SITRUSBERRY", "ADAMANT", "CLANGINGSCALES,CLOSECOMBAT,POISONJAB,DRAGONDANCE", "A",
      casual={"moves": "DRAGONCLAW,BRICKBREAK,POISONJAB,SCARYFACE"}),
    P("ARCANINE", 67, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "FLAREBLITZ,EXTREMESPEED,WILDCHARGE,CRUNCH", "A", only="nocasual"),
    P("TYRANITAR", 67, "SANDSTREAM", "LEFTOVERS", "ADAMANT", "STONEEDGE,CRUNCH,EARTHQUAKE,DRAGONDANCE", "BA",
      casual={"moves": "ROCKSLIDE,CRUNCH,BULLDOZE,SCARYFACE"}),
])
S("Ch16 - Marchetti, tag DOUBLE with Quent v1 vs player + Rook on the casting floor (field :FACTORY). Fire x1.2 softens "
  "Steel plating; Iron Head x1.5.",
  "MERIDIAN_MARCHETTI", "Helene", 2, 71, "Doctor, if you break one more thing in here -", [
    # SPINE Rev 21: the pair's one Mega (one per side; Quent has none). Fire x1.2 softens Steel plating here.
    P("HOUNDOOM", 69, "FLASHFIRE", "SITRUSBERRY", "TIMID", "DARKPULSE,FLAMETHROWER,SLUDGEBOMB,PROTECT", "S",
      mega="HOUNDOOMINITE"),
    P("CORVIKNIGHT", 70, "MIRRORARMOR", "LEFTOVERS", "IMPISH", "BRAVEBIRD,IRONHEAD,TAILWIND,ROOST", "BPD"),
    P("MABOSSTIFF", 71, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "CRUNCH,PLAYROUGH,WILDCHARGE,PROTECT", "BA"),
])
S("Ch16 - Dr. Quent, Marchetti's tag partner (field :FACTORY). Transition play both ways, for the data: Bronzong's Explosion "
  "wrecks the floor (-> Scrapyard, x1.3 on the Factory and x1.3 strike); three of Porygon-Z's Discharges restart the line.",
  "MERIDIAN_QUENT", "Percival", 1, 71, "Data! Glorious data! ...Why is Helene looking at me like that?", [
    P("BRONZONG", 69, "HEATPROOF", "SITRUSBERRY", "RELAXED", "GYROBALL,TRICKROOM,PROTECT,EXPLOSION", "PD", tr=True,
      casual={"moves": "GYROBALL,TRICKROOM,PROTECT,EXTRASENSORY"}),
    # Magnet Pull: +1 Defense on entry in the Scrapyard. Discharge spares a Levitating / Ground-immune partner only.
    P("MAGNEZONE", 70, "MAGNETPULL", "SITRUSBERRY", "MODEST", "THUNDERBOLT,FLASHCANNON,PROTECT,VOLTSWITCH", "BS"),
    # Download: +1 Speed on entry in the Factory. Discharge is a charging move.
    P("PORYGONZ", 71, "DOWNLOAD", "LIFEORB", "TIMID", "TRIATTACK,DISCHARGE,ICEBEAM,PROTECT", "S",
      casual={"item": "SITRUSBERRY"}),
])
S("Ch17 - Kroll holds the Sun Court in drowned Aurelia (field :CAVE). The Hammer's play again: one quake cracks the "
  "ceiling, the next brings it down on everyone (1/8, Rock-scaled); Rock Slide is x1.5 here.",
  "MERIDIAN_KROLL", "Sabine", 1, 75, "Nothing personal. The cradle's already on the lift.", [
    # SPINE Rev 21: Mega Sharpedo again (replaces Skuntank).
    P("SHARPEDO", 73, "SPEEDBOOST", "LIFEORB", "ADAMANT", "CRUNCH,LIQUIDATION,ICEFANG,PROTECT", "A", mega="SHARPEDONITE",
      hard={"moves": "CRUNCH,LIQUIDATION,PSYCHICFANGS,PROTECT"}),
    P("TOXICROAK", 73, "DRYSKIN", "LIFEORB", "JOLLY", "DRAINPUNCH,GUNKSHOT,SUCKERPUNCH,EARTHQUAKE", "A", only="nocasual"),
    P("HONCHKROW", 74, "SUPERLUCK", "SCOPELENS", "ADAMANT", "NIGHTSLASH,BRAVEBIRD,SUCKERPUNCH,ROOST", "A"),
    P("OBSTAGOON", 74, "GUTS", "FLAMEORB", "ADAMANT", "OBSTRUCT,KNOCKOFF,FACADE,CLOSECOMBAT", "A", casual={"item": "SITRUSBERRY"}),
    P("KINGAMBIT", 74, "SUPREMEOVERLORD", "BLACKGLASSES", "ADAMANT", "KOWTOWCLEAVE,IRONHEAD,SUCKERPUNCH,SWORDSDANCE", "HA", only="hard"),
    P("DRAPION", 75, "BATTLEARMOR", "SCOPELENS", "JOLLY", "KNOCKOFF,CROSSPOISON,EARTHQUAKE,ROCKSLIDE", "A"),
])
S("Ch17 (if Kroll was beaten publicly in Ch13) - Quent holds the Sun Court instead (field :CAVE). Rock x1.5 for Rock Slide; "
  "Metal Sound is x1.3 accurate in the echo. No transition play.",
  "MERIDIAN_QUENT", "Percival", 2, 75, "Oh, bother. Well. It was a very good reading.", [
    P("BRONZONG", 73, "LEVITATE", "LEFTOVERS", "RELAXED", "TRICKROOM,GYROBALL,ROCKSLIDE,METALSOUND", "PD", tr=True),
    P("MAGNEZONE", 73, "STURDY", "AIRBALLOON", "MODEST", "THUNDERBOLT,FLASHCANNON,VOLTSWITCH,METALSOUND", "BS", only="nocasual"),
    P("METAGROSS", 74, "CLEARBODY", "ASSAULTVEST", "ADAMANT", "METEORMASH,ZENHEADBUTT,ROCKSLIDE,BULLETPUNCH", "HA",
      mega="METAGROSSITE"),
    P("ROTOM", 74, "LEVITATE", "LEFTOVERS", "MODEST", "HYDROPUMP,THUNDERBOLT,WILLOWISP,VOLTSWITCH", "S", form=2, only="hard"),
    P("PORYGONZ", 75, "ADAPTABILITY", "LIFEORB", "TIMID", "TRIATTACK,DARKPULSE,ICEBEAM,THUNDERBOLT", "S",
      casual={"item": "SITRUSBERRY"}),
])

# --- THE EEVEE OCTAVE (SPINE Revision 19; design/EEVEE_OCTAVE.md) -----------------------------------------------
# Eight Glassfall orphans of the Prism Choir, each living beside one kingdom's Plate; in-world an Eevee becomes what
# it lives beside, so every singer's partner is at home on one field. Host: Vesper Lindqvist. Moved here from
# pbs/trainers_trials.txt at the Octave workstream's request (mapgen/REQUESTS.md); versions are theirs:
#   0   Ch2 Saltmere backstage double: Vesper + Lyra (both still Eevees), Grand Stage (TRAINER_FIELDS).
#   1   Ch13 Lucent cloister double: Vesper alone, Mindscape (TRAINER_FIELDS).
#   50  each singer's kingdom duel: a local partner + the Eeveelution at the next Warden's cap - 1 (map field).
#   60  the Crownhaven gauntlet: one Eeveelution with its type's Z-crystal, on the field it was raised beside (the
#       quest sets it), back to back with no healing, in the order the player helped them; then Vesper's Eevee with
#       the Eevium Z (Extreme Evoboost) on the Grand Stage. Lv 88 / host 90 against the Festival cap of 90 (bag
#       items allowed in battle, none between bouts); the bouts carry no bag of their own.
# Retired with the reshape: Carol v0, Aria..Carol v1-8, Vesper v2 (their TRAINER_FIELDS / ENTRY_FIELDS rows are dead).
S("Ch2 - Vesper, backstage at the Lantern Theatre after Gym 1, DOUBLE with Lyra (field :GRAND_STAGE). Two singers: "
  "sound and showpieces raise the applause; Swift hits both foes. Her Eevee 'hasn't decided which Imprint it belongs to yet'.",
  "OCTAVE_VESPER", "Vesper", 0, 19, "It hasn't decided yet. ...Neither have you, I think.", [
    P("EEVEE", 18, "ADAPTABILITY", "ORANBERRY", "JOLLY", "SWIFT,QUICKATTACK,BABYDOLLEYES,HELPINGHAND", "A", nick="Amen",
      hard={"item": "EVIOLITE", "moves": "SWIFT,COVET,BABYDOLLEYES,HELPINGHAND"}),
])
S("Ch2 - Lyra, Vesper's partner in the Saltmere double (field :GRAND_STAGE). Her Eevee becomes the Leafeon 'Moss' in her "
  "Ch3 quest; here it is still an Eevee that hums with her.",
  "OCTAVE_SINGER", "Lyra", 0, 19, "You sang back. ...Most people fidget.", [
    P("EEVEE", 17, "ANTICIPATION", "ORANBERRY", "MODEST", "SWIFT,COVET,CHARM,HELPINGHAND", "S", nick="Moss",
      casual={"moves": "SWIFT,TACKLE,CHARM,HELPINGHAND"}, hard={"item": "EVIOLITE"}),
])
S("Ch13 - Vesper in the Lucent Athenaeum cloister, optional DOUBLE (field :MINDSCAPE). Espeon is at home; Amen's Hyper Voice "
  "and Sylveon's Pixilate Hyper Voice are spread sound moves (x1.2 here), and the third one cracks the dream to Inverse.",
  "OCTAVE_VESPER", "Vesper", 1, 59, "The Choir says we were born lucky. I don't feel lucky.", [
    P("ESPEON", 56, "MAGICBOUNCE", "TWISTEDSPOON", "TIMID", "PSYCHIC,DAZZLINGGLEAM,SHADOWBALL,PROTECT", "S",
      casual={"ab": "SYNCHRONIZE"}),
    P("UMBREON", 56, "INNERFOCUS", "LEFTOVERS", "CALM", "FOULPLAY,SNARL,HELPINGHAND,WISH", "SD", only="nocasual"),
    P("SYLVEON", 57, "PIXILATE", "SITRUSBERRY", "MODEST", "HYPERVOICE,MYSTICALFIRE,CALMMIND,PROTECT", "BS",
      casual={"ab": "CUTECHARM", "moves": "MOONBLAST,MYSTICALFIRE,CALMMIND,PROTECT"}),
    P("EEVEE", 58, "ADAPTABILITY", "EVIOLITE", "JOLLY", "HYPERVOICE,DOUBLEEDGE,QUICKATTACK,HELPINGHAND", "A", nick="Amen"),
])
# -- v50: the kingdom duels (quest climaxes on the singer's own ground; the map's field). Partner first, then the
#    Eeveelution at the next Warden's cap - 1 (Lento and Carol at their chapters' caps - 1). Real sets, no seeds.
def octave_duel(name, cap, quest, lose, mons):
    S("Kingdom duel - %s (%s)" % (name, quest), "OCTAVE_SINGER", name, 50, cap, lose, mons)
octave_duel("Lyra", 19, "EL_OCTAVE_MOSS, Gossamer Wood, Ch3, cap 19: Silkwood, Grass x1.2 for Moss", "You stood still for it. Most people fidget.", [
    P("SKIDDO", 17, "SAPSIPPER", "ORANBERRY", "IMPISH", "RAZORLEAF,LEECHSEED,GROWTH,TACKLE", "BPD", only="nocasual"),
    P("LEAFEON", 18, "LEAFGUARD", "ORANBERRY", "JOLLY", "RAZORLEAF,QUICKATTACK,BITE,SWIFT", "A", nick="Moss",
      hard={"moves": "RAZORLEAF,QUICKATTACK,BITE,TAKEDOWN"}),
])
octave_duel("Aria", 23, "IS_OCTAVE_DROWNED_NOTE, Ebbmouth, Ch4, cap 23", "Ha! Wrong note, right song. Bersi'll love it.", [
    P("SPHEAL", 21, "THICKFAT", "ORANBERRY", "MODEST", "POWDERSNOW,WATERGUN,ROLLOUT,DEFENSECURL", "BS", only="nocasual"),
    P("VAPOREON", 22, "WATERABSORB", "ORANBERRY", "BOLD", "WATERGUN,BITE,HAZE,QUICKATTACK", "BPD", nick="Brine",
      hard={"moves": "WATERGUN,BITE,HAZE,SWIFT"}),
])
octave_duel("Cadence", 27, "ZE_OCTAVE_OFF_BEAT, the Lowlight, Ch5, cap 27", "Off the beat. Mine, not yours. Again tomorrow?", [
    P("KLINK", 25, "PLUS", "ORANBERRY", "MODEST", "CHARGEBEAM,VISEGRIP,CHARGE,METALSOUND", "BS", only="nocasual"),
    P("JOLTEON", 26, "VOLTABSORB", "SITRUSBERRY", "TIMID", "THUNDERSHOCK,DOUBLEKICK,QUICKATTACK,THUNDERWAVE", "S",
      nick="Snare", hard={"moves": "THUNDERSHOCK,DOUBLEKICK,BITE,THUNDERWAVE"}),
])
octave_duel("Sona", 31, "OS_OCTAVE_NOON_BELL, the Temple of the Noon Sun, Ch6, cap 31", "I heard that coming. I still couldn't stop it.", [
    P("BALTOY", 29, "LEVITATE", "ORANBERRY", "CALM", "EXTRASENSORY,ROCKTOMB,COSMICPOWER,RAPIDSPIN", "SD", only="nocasual"),
    P("ESPEON", 30, "MAGICBOUNCE", "SITRUSBERRY", "TIMID", "PSYBEAM,SWIFT,MORNINGSUN,BITE", "S", nick="Noon",
      casual={"ab": "SYNCHRONIZE", "moves": "PSYBEAM,SWIFT,QUICKATTACK,BITE"}),
])
octave_duel("Noct", 35, "NA_OCTAVE_LAMPS_OUT, Mirefen ferry steps at night, Ch7, cap 35", "...Good. Now you know where the dark is.", [
    P("MURKROW", 33, "PRANKSTER", "ORANBERRY", "JOLLY", "WINGATTACK,ASSURANCE,TAUNT,HAZE", "A", only="nocasual",
      casual={"ab": "INSOMNIA"}),
    P("UMBREON", 34, "INNERFOCUS", "SITRUSBERRY", "CALM", "FOULPLAY,SNARL,CONFUSERAY,MOONLIGHT", "SD", nick="Wick"),
])
octave_duel("Forte", 39, "AS_OCTAVE_TOO_LOUD, the Crucible, Ch8, cap 39", "Too loud? ...No. Just right. You were louder.", [
    P("CARKOL", 37, "STEAMENGINE", "ORANBERRY", "ADAMANT", "FLAMECHARGE,ANCIENTPOWER,SMACKDOWN,STEALTHROCK", "BA", only="nocasual"),
    P("FLAREON", 38, "FLASHFIRE", "SITRUSBERRY", "ADAMANT", "FIREFANG,BITE,QUICKATTACK,TAKEDOWN", "A", nick="Bellows",
      casual={"ab": "GUTS"}),
])
octave_duel("Lento", 59, "AN_OCTAVE_STILL_WATER, the Mirror Mere, Ch13, cap 59", "Slowly, slowly. Slowly, slowly. You got there first anyway.", [
    P("FROSLASS", 57, "CURSEDBODY", "SITRUSBERRY", "TIMID", "ICEFANG,HEX,WILLOWISP,DESTINYBOND", "A", only="nocasual"),
    P("GLACEON", 58, "ICEBODY", "LEFTOVERS", "MODEST", "BLIZZARD,FREEZEDRY,ICESHARD,MIRRORCOAT", "S", nick="Hush"),
])
octave_duel("Carol", 90, "CR_OCTAVE_NINTH_VERSE, the Glassfall Memorial Garden, Ch20, cap 90", "And they all lived. That's the whole ending. They all lived.", [
    P("FLORGES", 87, "FLOWERVEIL", "LEFTOVERS", "CALM", "MOONBLAST,PETALBLIZZARD,WISH,AROMATHERAPY", "SD", only="nocasual"),
    P("SYLVEON", 88, "PIXILATE", "SITRUSBERRY", "MODEST", "HYPERVOICE,MOONBLAST,DRAININGKISS,CALMMIND", "BS", nick="Ribbon",
      casual={"ab": "CUTECHARM"}),
])
# -- v60: the Crownhaven gauntlet. Each Eeveelution shines on its home field with its Z-move (a Z-move is its type
#    for every field rule; base-move rules don't carry over; on the Grand Stage a Z-move raises the applause).
OCT_BOUT_LV, OCT_HOST_LV = 87, 89   # Festival cap 90; Hard +1, Casual -4 (variants()). Target (coordinator): hard but fair
# for a well-built team at the cap, beatable with planning. Harness (/home/claude/work/trainers2/run_late.rb, a well-built
# Lv 90 six, AI-piloted, a few Full Restores / Hyper Potions carried through, no healing between bouts, 10 orders):
#   87 / 89: no plan 1 of 10 full clears on Standard (6.6 of 9 bouts), 0 of 10 on Hard (4.4); leading each bout with
#            the Pokemon that takes its type best ("planned") 9 of 10 Standard, 8 of 10 Hard; Casual 9 of 10 unplanned.
#   88 / 90: planned 10 / 8 of 10, no plan 1 / 0.  85 / 87: planned 9 / 10, no plan 2 / 0. The killers are the Z-moves
#   (36 of 55 knockouts): one per bout, on the home field, into whatever leads - so the lead is the plan.
def octave_bout(name, lose, mon):
    S("Gauntlet bout - %s (v60; the quest sets the field: plugins/Prismfall Trials/012_Trials_Octave.rb SINGERS)" % name,
      "OCTAVE_SINGER", name, 60, 90, lose, [mon], nobag=True)
# Flower Garden stage 3: Grass x1.5 for Bloom Doom (Leaf Blade 90 -> 175), and the Z-move grows the garden; Swords Dance
# first if it can. Leaf Guard keeps it status-free in the meadow. Knock Off for the Ghosts and Psychics.
octave_bout("Lyra", "It bloomed for you. It doesn't do that for everyone.",
    P("LEAFEON", OCT_BOUT_LV, "LEAFGUARD", "GRASSIUMZ", "JOLLY", "LEAFBLADE,KNOCKOFF,SWORDSDANCE,SYNTHESIS", "A", nick="Moss",
      casual={"moves": "LEAFBLADE,KNOCKOFF,QUICKATTACK,SYNTHESIS"}))
# Water Surface: Water Absorb sips 1/16 a turn, Water x1.5 for Hydro Vortex (Scald 80 -> 160); Wish keeps it afloat
# through a chain; Ice Beam for the Grass and Dragon answers.
octave_bout("Aria", "The tide took the note. That's all right. It brings them back.",
    P("VAPOREON", OCT_BOUT_LV, "WATERABSORB", "WATERIUMZ", "BOLD", "SCALD,ICEBEAM,WISH,PROTECT", "BPD", nick="Brine",
      casual={"moves": "SCALD,ICEBEAM,WISH,HAZE"}))
# Neon Grid: Volt Absorb starts charged and heals every turn, Electric x1.5 for Gigavolt Havoc (Thunderbolt 90 -> 175);
# Shadow Ball for the Ghosts and Psychics; Discharge reboots a Blackout (the player's quakes and floods short the grid).
octave_bout("Cadence", "Off the beat. Mine, not yours.",
    P("JOLTEON", OCT_BOUT_LV, "VOLTABSORB", "ELECTRIUMZ", "TIMID", "THUNDERBOLT,SHADOWBALL,DISCHARGE,HYPERVOICE", "S", nick="Snare",
      casual={"moves": "THUNDERBOLT,SHADOWBALL,DISCHARGE,QUICKATTACK"}))
# Mindscape: Psychic x1.5 for Shattered Psyche (Psychic 90 -> 175), Magic Bounce sends hazards and status home, and
# three damaging sound moves (Hyper Voice) crack the dream into the Inverse Field, where Dark and Bug answers resist.
octave_bout("Sona", "I heard that coming. I still couldn't stop it.",
    P("ESPEON", OCT_BOUT_LV, "MAGICBOUNCE", "PSYCHIUMZ", "TIMID", "PSYCHIC,SHADOWBALL,HYPERVOICE,CALMMIND", "S", nick="Noon",
      casual={"ab": "SYNCHRONIZE", "moves": "PSYCHIC,SHADOWBALL,HYPERVOICE,MORNINGSUN"}))
# New Moon: Dark x1.5 for Black Hole Eclipse (Dark Pulse 80 -> 160); the wall of the Octave: Wish (Moonlight fails
# under a new moon), Snarl to blunt special answers, Foul Play turns a physical sweeper's Attack against it.
octave_bout("Noct", "...Good night.",
    P("UMBREON", OCT_BOUT_LV, "INNERFOCUS", "DARKINIUMZ", "CALM", "DARKPULSE,FOULPLAY,SNARL,WISH", "SD", nick="Wick",
      casual={"moves": "DARKPULSE,FOULPLAY,SNARL,YAWN"}))
# Volcanic: Lava Plume primes eruptions (+1 to Fire types, lava on grounded foes); Inferno Overdrive from Flare Blitz
# (120 -> 190). Guts, not Flash Fire: the field lights Flash Fire, and a lit Inferno Overdrive one-shot a Lv 95
# Vaporeon through the resist in the Octave workstream's real-engine run. Guts pays off if the lava burns it.
octave_bout("Forte", "Too loud? ...No. Just right, and you were louder.",
    P("FLAREON", OCT_BOUT_LV, "GUTS", "FIRIUMZ", "ADAMANT", "FLAREBLITZ,SUPERPOWER,QUICKATTACK,LAVAPLUME", "A", nick="Bellows",
      casual={"moves": "FLAREBLITZ,SUPERPOWER,QUICKATTACK,BITE"}))
# Frozen Lake: Ice Body heals without hail, Ice x1.5 for Subzero Slammer (Ice Beam 90 -> 175); Ice Shard slides (+1
# Speed) and reseals a crack; Freeze-Dry for the Water types the cracked lake would favour.
octave_bout("Lento", "Slowly, slowly. You got there first anyway.",
    P("GLACEON", OCT_BOUT_LV, "ICEBODY", "ICIUMZ", "MODEST", "ICEBEAM,FREEZEDRY,SHADOWBALL,ICESHARD", "S", nick="Hush",
      casual={"moves": "ICEBEAM,FREEZEDRY,SHADOWBALL,MIRRORCOAT"}))
# Fairy Tale: Fairy x1.5 for Twinkle Tackle (Moonblast 95 -> 175); Draining Kiss x2 here; Pixilate Hyper Voice is a
# second Fairy attack; Mystical Fire for the Steel answer.
octave_bout("Carol", "And they all lived. That's the whole ending.",
    P("SYLVEON", OCT_BOUT_LV, "PIXILATE", "FAIRIUMZ", "MODEST", "MOONBLAST,HYPERVOICE,MYSTICALFIRE,DRAININGKISS", "BS", nick="Ribbon",
      casual={"ab": "CUTECHARM", "moves": "MOONBLAST,SWIFT,MYSTICALFIRE,DRAININGKISS"}))
# The host: Eevee "Amen" on the Grand Stage. Extreme Evoboost (Last Resort + Eevium Z: +2 to every stat) is a showpiece
# that lifts the applause; then Stored Power (20 + 20 per boost) or Last Resort (Normal x1.3/x1.5 on the stage, x1.3
# as the grand finale, Adaptability). Shadow Ball for the Ghosts that ignore Last Resort; Quick Attack to finish.
S("Gauntlet finale - Vesper's Eevee 'Amen' with the Eevium Z (v60; field :GRAND_STAGE from the quest)",
  "OCTAVE_VESPER", "Vesper", 60, 90, "There. That's every note we have. ...You were worth all of them.", [
    P("EEVEE", OCT_HOST_LV, "ADAPTABILITY", "EEVIUMZ", "HASTY", "LASTRESORT,STOREDPOWER,SHADOWBALL,QUICKATTACK", "MX", nick="Amen",
      casual={"moves": "LASTRESORT,SWIFT,SHADOWBALL,QUICKATTACK"}),
], nobag=True)

# --- THE ASHKAAR-ISENMAR WAR: the Battle of the Glass Dunes (Ch19, cap 85; SPINE Revision 18: fought on land) -------
# story/14_WAR_AND_BLESSING.md "The battle": from the Dry Tide, a gauntlet through the lines of the side the player did
# NOT choose, then a partner battle on the Glass Dunes, then the legendary. Map defaults (FIELD_DEFAULTS.yaml):
#   920 the Rimed Sands (Isenmar's trench-lines on frozen sand)  DESERT       Isenmar soldiers 0 + Captain 0
#   924 the Ashkaar Siege Camp (earthworks)                       Cinderglass  Ashkaar soldiers 0 + Captain 0
#   925 the Steamline (stand between: both lines)                  BLEED        Ashkaar soldier M 1, Isenmar soldier M 1
#                                                                  (borrows only the war's fields, MAP_BORROW_POOLS)
#   926 the Glass Dunes (between the hosts)                        DESERT -> FLOODED_DUNES / GLASS_DUNES (139/140)
#       singles on the crest: Ashkaar soldier F 1, Isenmar soldier F 1
#       partner doubles: back Ashkaar = Sigrun (LEADER_SIGRUN 19) vs Isenmar Captain 1 + Isenmar soldier M 2;
#                        back Isenmar = Marisol (LEADER_MARISOL 19) vs Ashkaar Captain 1 + Ashkaar soldier M 2;
#                        stand between = Sigrun vs Isenmar Captain 1 + Ashkaar Captain 1 (both lines turn on the PC).
# Generic "Soldier" / "Captain", version = encounter number like the grunts. No bag items. Partners have one version only.
# THE GROUND DECIDES THE WAR. Desert: Ground x1.2, Fire x1.2, Ice x0.75, Water x0.8; Ground types take x0.67 from special
# attacks; Sand Rush / Sand Force / Sand Veil / Solar Power work without weather (Solar Power costs no HP); hail can't
# form; sun lasts 2 turns longer, sandstorm 3. Each host fights to change the ground under it:
#   Isenmar brings the SEA. Rain (Drizzle, Rain Dance) or three floods soak the dunes into the Superbloom: the Water and
#   Ice nerfs go, Ludicolo's Grass is x1.5, Swift Swim runs in the rain. Only Kyogre's heavy rain or Origin Pulse drags
#   the real flood-sea in (FLOODED_DUNES: Water x1.3, Ice x1.2, Swift Swim on, the rest wade at x0.75). If Ashkaar has
#   glassed the dunes, big Ice moves (thermal shock) and quakes crack the glass - three cracks in the rain break it into
#   the flood - and three floods (Surf, Muddy Water, Hydro Pump) drown it again.
#   Ashkaar brings the GLASS. Sun (Drought) lasts 7 turns here and Solar Power is free; two searing moves (Eruption,
#   Overheat, Blast Burn, Blue Flare...) fuse the dunes into GLASS_DUNES: Fire x1.2, Fire types draw 1/16 HP a turn from
#   the glass, Ice x0.8, nothing freezes, Solar Beam / Flash Cannon / Power Gem refract x1.3, sun 2 turns longer, no
#   sandstorm. Every Fire attack anneals a crack, so a Fire team keeps its glass.
# Counterplay: take the weather (your own rain or sun), Wide Guard and Protect against the spread moves, Water Absorb /
# Storm Drain / Flash Fire switch-ins, and KO the setter first. Each partner brings the answer to the other host's plan.
def soldier(tt, nm, v, lose, mons, note):
    S("Ch19 war - " + note, tt, nm, v, 85, lose, mons, nobag=True)
# -- Ashkaar (Fire / Dragon / Rock) -----------------------------------------------------------------------------------
# On Cinderglass: Rock x1.3 and obsidian edges, Magma Armor +1 Def, Steam Engine and Sand Rush work, Fire and Water types
# ride the geysers. Three Lava Plumes re-melt it to Volcanic.
soldier("ASHKAAR_SOLDIER_M", "Soldier", 0, "The Dominar will hear of this!", [
    P("MAGCARGO", 79, "MAGMAARMOR", "SITRUSBERRY", "BOLD", "LAVAPLUME,ANCIENTPOWER,EARTHPOWER,RECOVER", "BPD"),
    P("DRUDDIGON", 80, "ROUGHSKIN", "ROCKYHELMET", "ADAMANT", "DRAGONCLAW,ROCKSLIDE,SUPERPOWER,GLARE", "HA", only="nocasual"),
], "Ashkaar siege line, the earthworks (map 924, Cinderglass)")
soldier("ASHKAAR_SOLDIER_F", "Soldier", 0, "Hold the line - hold - oh, forget it.", [
    P("NINETALES", 79, "DROUGHT", "HEATROCK", "TIMID", "FLAMETHROWER,SOLARBEAM,WILLOWISP,NASTYPLOT", "S"),
    P("FLYGON", 80, "LEVITATE", "SITRUSBERRY", "JOLLY", "DRAGONCLAW,STONEEDGE,EARTHQUAKE,UTURN", "A", only="nocasual"),
], "Ashkaar siege line, the earthworks (map 924, Cinderglass)")
soldier("ASHKAAR_SOLDIER_M", "Soldier", 1, "Tell them we burned bright.", [
    # The Steamline is a Bleed that borrows the war's fields every 3 rounds (Volcanic, Cinderglass, Frozen Lake, Desert,
    # the flood, the glass...); off-type attacks are x1.2 there (Rock Slide, Earthquake). Lava Plume primes a borrowed Volcanic.
    P("CAMERUPT", 80, "MAGMAARMOR", "SITRUSBERRY", "QUIET", "LAVAPLUME,EARTHPOWER,ROCKSLIDE,YAWN", "BS"),
    P("TYRANTRUM", 81, "ROCKHEAD", "SITRUSBERRY", "ADAMANT", "HEADSMASH,DRAGONCLAW,EARTHQUAKE,DRAGONDANCE", "A", only="nocasual"),
], "the Steamline, Ashkaar side (map 925, Bleed; stand between)")
soldier("ASHKAAR_SOLDIER_F", "Soldier", 1, "My wing's still in the air. You're not done.", [
    # On the dunes Flare Blitz is x1.2; Talonflame scouts, Turtonator makes the glass.
    P("TALONFLAME", 80, "FLAMEBODY", "SHARPBEAK", "JOLLY", "BRAVEBIRD,FLAREBLITZ,UTURN,ROOST", "A"),
    # Two Overheats are the two searing moves that fuse the dunes; then it draws 1/16 a turn from the glass (Fire type)
    # and Flash Cannon refracts x1.3 for the Fairy and Ice answers. Shell Armor: no crits.
    P("TURTONATOR", 81, "SHELLARMOR", "WHITEHERB", "MODEST", "OVERHEAT,DRAGONPULSE,FLASHCANNON,PROTECT", "BS",
      only="nocasual", hard={"moves": "OVERHEAT,DRACOMETEOR,FLASHCANNON,SHELLSMASH"}),
], "the Glass Dunes, Ashkaar crest (map 926, Desert)")
soldier("ASHKAAR_OFFICER", "Captain", 0, "Dragons bow to no Accord. ...I'm not a dragon. Go.", [
    # Cinderglass: Drought sun, Lava Plume x3 re-melts it to Volcanic (Fire Pokemon draw on the magma).
    P("TORKOAL", 82, "DROUGHT", "SITRUSBERRY", "BOLD", "LAVAPLUME,EARTHPOWER,SOLARBEAM,WILLOWISP", "PD"),
    P("COALOSSAL", 82, "STEAMENGINE", "SITRUSBERRY", "BRAVE", "HEATCRASH,STONEEDGE,TARSHOT,ROCKPOLISH", "HA"),
    P("ARCANINE", 83, "FLASHFIRE", "SITRUSBERRY", "ADAMANT", "FLAREBLITZ,WILDCHARGE,EXTREMESPEED,CLOSECOMBAT", "A", only="nocasual"),
    # Stone Edge is x1.3 x1.3 on obsidian; Ground x1.2.
    P("GARCHOMP", 84, "ROUGHSKIN", "LUMBERRY", "JOLLY", "DRAGONCLAW,STONEEDGE,EARTHQUAKE,SWORDSDANCE", "A",
      casual={"moves": "DRAGONCLAW,STONEEDGE,EARTHQUAKE,SANDSTORM"}),
], "Ashkaar siege camp officer, the earthworks gate (map 924, Cinderglass)")
# Partner double on the Glass Dunes (vs the PC + Marisol, or vs the PC + Sigrun with the Isenmar Captain if standing
# between). THE GLASS PLAN: Torkoal's Drought (7 turns here) + Eruption, a spread searing move (Fire x1.2 x1.5 in sun);
# a second searing move (Charizard's Overheat, or Eruption again) fuses the dunes to glass, where every Fire type draws
# 1/16 a turn, Fire stays x1.2, Steam Engine Coalossal enters at +1 Speed and Tar Shot makes the target weak to the next
# Eruption; Charizard's Solar Power is free on the dunes, and its Solar Beam (no charge in the sun) is x1.5 on the
# sand and refracts x1.3 off the glass. No quakes in this line: they would crack its own glass. Answer: Marisol's
# Drizzle takes the sky (rain halves the Fire), Wide Guard, and KO Torkoal before the second searing move lands.
soldier("ASHKAAR_OFFICER", "Captain", 1, "Glass or sand, I held my ground. ...Your ground, now.", [
    P("TORKOAL", 82, "DROUGHT", "HEATROCK", "QUIET", "ERUPTION,EARTHPOWER,SOLARBEAM,PROTECT", "BS", tr=True,
      casual={"item": "SITRUSBERRY", "moves": "HEATWAVE,EARTHPOWER,SOLARBEAM,PROTECT"}),
    P("COALOSSAL", 83, "STEAMENGINE", "SITRUSBERRY", "ADAMANT", "ROCKSLIDE,FLAREBLITZ,TARSHOT,PROTECT", "HA",
      only="nocasual"),
    # Intimidate for the pair; Extreme Speed picks off what the Eruptions left.
    P("ARCANINE", 83, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "FLAREBLITZ,EXTREMESPEED,WILDCHARGE,PROTECT", "A"),
    P("GARCHOMP", 84, "ROUGHSKIN", "LUMBERRY", "JOLLY", "DRAGONCLAW,STONEEDGE,FIREFANG,PROTECT", "A",
      hard={"item": "LIFEORB", "moves": "SCALESHOT,STONEEDGE,FIREFANG,PROTECT"}),
], "the Glass Dunes, Ashkaar line officer (map 926, Desert; partner double)")
soldier("ASHKAAR_SOLDIER_M", "Soldier", 2, "Sand in my teeth. Glass in my boots. Worth it.", [
    P("CHARIZARD", 81, "SOLARPOWER", "SITRUSBERRY", "TIMID", "HEATWAVE,OVERHEAT,AIRSLASH,SOLARBEAM", "S",
      casual={"ab": "BLAZE", "moves": "HEATWAVE,AIRSLASH,DRAGONPULSE,PROTECT"}, hard={"item": "CHARCOAL"}),
    # Mold Breaker: Rock Slide (spread) through Sturdy / Multiscale; Dragon Claw for Sigrun's dragons when she stands in.
    P("HAXORUS", 82, "MOLDBREAKER", "SITRUSBERRY", "JOLLY", "DRAGONCLAW,ROCKSLIDE,POISONJAB,PROTECT", "A",
      only="nocasual", hard={"moves": "DRAGONCLAW,ROCKSLIDE,POISONJAB,DRAGONDANCE"}),
    # Hard: a second Drought to take the sky back from Marisol's rain.
    P("NINETALES", 82, "DROUGHT", "HEATROCK", "TIMID", "HEATWAVE,SOLARBEAM,ENCORE,PROTECT", "S", only="hard"),
], "the Glass Dunes, Ashkaar line (map 926, Desert; partner double with Captain 1)")
# -- Isenmar (Water / Ice) --------------------------------------------------------------------------------------------
# On the dunes Ice is x0.75 and Water x0.8 until the sea comes: Drizzle (or three floods) soaks the sand, the nerfs
# lift, Swift Swim runs in the rain and Ludicolo's Grass x1.5 in the bloom. Their Ground types hide in the sand.
soldier("ISENMAR_SOLDIER_M", "Soldier", 0, "Skaldfast stands. I don't, apparently.", [
    # Mamoswine is at home on frozen sand: Earthquake x1.2, special attacks x0.67 against it, Ice Shard for the dragons.
    P("MAMOSWINE", 79, "THICKFAT", "SITRUSBERRY", "ADAMANT", "EARTHQUAKE,ICICLECRASH,ICESHARD,STEALTHROCK", "A"),
    # Rain Dance soaks the dunes (Superbloom: the Water nerf lifts), then Swift Swim; Muddy Water counts as a flood.
    P("SEISMITOAD", 80, "SWIFTSWIM", "SITRUSBERRY", "MODEST", "RAINDANCE,MUDDYWATER,EARTHPOWER,SLUDGEWAVE", "S",
      only="nocasual"),
], "the Rimed Sands, Isenmar trench-line (map 920, Desert)")
soldier("ISENMAR_SOLDIER_F", "Soldier", 0, "We froze the sand for nothing. It just keeps being sand.", [
    P("PELIPPER", 79, "DRIZZLE", "DAMPROCK", "MODEST", "HURRICANE,SCALD,UTURN,ROOST", "BS",
      casual={"ab": "KEENEYE", "item": "SITRUSBERRY"}),
    P("LUDICOLO", 80, "SWIFTSWIM", "SITRUSBERRY", "MODEST", "GIGADRAIN,HYDROPUMP,ICEBEAM,LEECHSEED", "S", only="nocasual"),
], "the Rimed Sands, Isenmar trench-line (map 920, Desert)")
soldier("ISENMAR_SOLDIER_M", "Soldier", 1, "Ice remembers. So will I.", [
    # The Steamline's Bleed borrows the war's fields: on a borrowed Frozen Lake their Ice is x1.5, on the borrowed
    # flood their Water x1.3; off-type attacks (Earth Power, Clear Smog) are x1.2 there. Thick Fat for the borrowed Volcanic.
    P("WALREIN", 80, "THICKFAT", "LEFTOVERS", "MODEST", "SURF,ICEBEAM,ENCORE,PROTECT", "BS"),
    P("GASTRODON", 81, "STORMDRAIN", "SITRUSBERRY", "CALM", "SCALD,EARTHPOWER,RECOVER,CLEARSMOG", "SD", only="nocasual"),
], "the Steamline, Isenmar side (map 925, Bleed; stand between)")
soldier("ISENMAR_SOLDIER_F", "Soldier", 1, "The whale's awake and I lose to you. Some war.", [
    # Drizzle soaks the dunes (Superbloom: the Water and Ice nerfs lift) for Kingdra's Swift Swim; if the dunes are
    # glassed, Ice Beam cracks them (three cracks in the rain break the glass into the flood) and Hydro Pump is a flood.
    P("POLITOED", 80, "DRIZZLE", "DAMPROCK", "CALM", "SCALD,ICEBEAM,ENCORE,PERISHSONG", "SD",
      casual={"ab": "WATERABSORB", "item": "SITRUSBERRY", "moves": "SCALD,ICEBEAM,ENCORE,HYPNOSIS"}),
    P("KINGDRA", 81, "SWIFTSWIM", "SITRUSBERRY", "MODEST", "HYDROPUMP,DRACOMETEOR,ICEBEAM,RAINDANCE", "S", only="nocasual"),
], "the Glass Dunes, Isenmar crest (map 926, Desert)")
soldier("ISENMAR_OFFICER", "Captain", 0, "Tell the Thane the line held as long as it could.", [
    # The trench officer opens with the rain: Superbloom lifts the Water nerf and Ludicolo drinks the sand (Grass x1.5).
    P("POLITOED", 82, "DRIZZLE", "DAMPROCK", "CALM", "SCALD,ICEBEAM,ENCORE,HYPNOSIS", "SD",
      casual={"ab": "WATERABSORB", "item": "SITRUSBERRY"}),
    P("LUDICOLO", 83, "SWIFTSWIM", "LIFEORB", "MODEST", "GIGADRAIN,HYDROPUMP,ICEBEAM,RAINDANCE", "S",
      casual={"item": "SITRUSBERRY"}),
    P("MAMOSWINE", 83, "THICKFAT", "SITRUSBERRY", "ADAMANT", "EARTHQUAKE,ICICLECRASH,ICESHARD,STEALTHROCK", "A", only="nocasual"),
    # The sled-host's mount. Water Absorb against the rain team mirrors; Freeze-Dry for the Ground answers.
    P("LAPRAS", 84, "WATERABSORB", "LEFTOVERS", "MODEST", "HYDROPUMP,FREEZEDRY,THUNDERBOLT,ICESHARD", "BS"),
], "the Rimed Sands, Isenmar sled-host officer (map 920, Desert)")
# Partner double on the Glass Dunes (vs the PC + Sigrun). THE SEA PLAN: Pelipper's Drizzle and Tailwind; rain soaks the
# dunes into the Superbloom (the Water and Ice nerfs lift; Mamoswine's and Seismitoad's Ground stays x1.2) and, once
# Kyogre's flood is in, holds it there. Kingdra's Swift Swim on top of Tailwind; Arctovish's Fishious Rend doubles when it
# moves first, which in rain + Tailwind is always. On glass, Earthquake, Icicle Crash and Ice Beam crack it (shards hit
# the PC's side) and in the rain the third crack drops everyone into the flood. Mamoswine leads beside the bird so its
# Earthquake spares it. Answer: Sigrun's dragons resist Water; Heat Wave and two Fire attacks bake the bloom back to
# sand; Protect / Wide Guard against Muddy Water; KO Pelipper first.
soldier("ISENMAR_OFFICER", "Captain", 1, "The sea came all this way for us. ...And still.", [
    P("PELIPPER", 82, "DRIZZLE", "DAMPROCK", "MODEST", "HURRICANE,SCALD,TAILWIND,PROTECT", "BS",
      casual={"ab": "KEENEYE", "item": "SITRUSBERRY", "moves": "HURRICANE,SCALD,ROOST,PROTECT"}),
    P("KINGDRA", 83, "SWIFTSWIM", "SITRUSBERRY", "MODEST", "MUDDYWATER,DRACOMETEOR,ICEBEAM,PROTECT", "S", only="nocasual"),
    # Freeze-Dry hits Water types for 2x and is a big Ice move: three freeze the flood into a Frozen Lake, Isenmar's
    # second ground (and it cracks a glass crust).
    P("LAPRAS", 83, "WATERABSORB", "SITRUSBERRY", "MODEST", "HYDROPUMP,FREEZEDRY,ICESHARD,PROTECT", "BS"),
    P("ARCTOVISH", 84, "WATERABSORB", "SITRUSBERRY", "ADAMANT", "FISHIOUSREND,ICICLECRASH,PSYCHICFANGS,PROTECT", "HA",
      hard={"item": "MYSTICWATER"}, casual={"moves": "LIQUIDATION,ICICLECRASH,PSYCHICFANGS,PROTECT"}),
], "the Glass Dunes, Isenmar line officer (map 926, Desert; partner double)")
soldier("ISENMAR_SOLDIER_M", "Soldier", 2, "The tide's on our side. It's just slow about it.", [
    P("MAMOSWINE", 81, "THICKFAT", "SITRUSBERRY", "ADAMANT", "EARTHQUAKE,ICICLECRASH,ICESHARD,ROCKSLIDE", "A"),
    P("SEISMITOAD", 82, "SWIFTSWIM", "SITRUSBERRY", "MODEST", "MUDDYWATER,EARTHPOWER,SLUDGEWAVE,PROTECT", "S", only="nocasual"),
    P("CLOYSTER", 82, "SKILLLINK", "WHITEHERB", "ADAMANT", "ICICLESPEAR,ROCKBLAST,SHELLSMASH,PROTECT", "A", only="hard"),
], "the Glass Dunes, Isenmar line (map 926, Desert; partner double with Captain 1)")
# -- The partners (one version: the same ally in every mode), as story/38_SCRIPT_CH19.md "the lines" lists them
# (2026-11-25; they were Flygon / Dragonite / Salamence and Pelipper / Lanturn / Gyarados for the Rev 18 Glass Dunes
# double). Lv 83-84, under Gym 18's 85: this is before her badge. No Mega: the side's one Mega is the player's.
S("Ch19 war partner - Sigrun beside the PC in the lines (backing Ashkaar: 920 :FROZEN_LAKE vs the Thane's Hirdmen; "
  "standing between: 925 :BLEED vs the mixed pair). Against the ice: Heat Wave is a crack in the frozen sand (three "
  "Fire attacks or heavy blows break it), Infiltrator Dragapult ignores the Aurora Veil, Mold Breaker Haxorus brings "
  "Close Combat for the Ice types. Her dragons are 4x weak here: protect them.",
  "LEADER_SIGRUN", "Sigrun", 19, 85, "Hold here. Let them come to us.", [
    P("HAXORUS", 83, "MOLDBREAKER", "YACHEBERRY", "JOLLY", "DRAGONCLAW,CLOSECOMBAT,XSCISSOR,PROTECT", "A"),
    P("DRAGAPULT", 84, "INFILTRATOR", "YACHEBERRY", "NAIVE", "DRAGONDARTS,FLAMETHROWER,SHADOWBALL,PROTECT", "MX"),
    P("SALAMENCE", 84, "INTIMIDATE", "YACHEBERRY", "TIMID", "HEATWAVE,DRAGONPULSE,TAILWIND,PROTECT", "S", nick="Dreamwing"),
], nobag="partner")
S("Ch19 war partner - Marisol beside the PC in the lines (backing Isenmar: 924 :DESERT vs the Ember-Riders). Against "
  "the sand: Kingdra's Rain Dance soaks the dunes into the Superbloom (the Water nerf lifts, Fire is halved in the rain) "
  "and switches on both Swift Swimmers; Lucky's Intimidate blunts Tyranitar, Dracozolt and the Hisuian Arcanine.",
  "LEADER_MARISOL", "Marisol", 19, 85, "Ha! Keep your head down and your Pokemon up.", [
    P("BARRASKEWDA", 83, "SWIFTSWIM", "MYSTICWATER", "ADAMANT", "LIQUIDATION,CLOSECOMBAT,PSYCHICFANGS,PROTECT", "A"),
    P("KINGDRA", 84, "SWIFTSWIM", "DAMPROCK", "MODEST", "RAINDANCE,MUDDYWATER,DRAGONPULSE,PROTECT", "S"),
    P("GYARADOS", 84, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "WATERFALL,ICEFANG,THUNDERWAVE,PROTECT", "A", nick="Lucky"),
], nobag="partner")

# ------------------------------------------------------------------------------
# Riot Punk Zara (Zara Rourke): an original Nadir street rival who wears the punk art first drawn for the Venam cameo
# (gemini_recommends/2026-11-24_cameo-venam-original-and-transfer; Venam herself is back in her Rejuvenation look).
# Optional fights. v0: Mirefen's graffiti ring after Gym 6 (Ch7, one level under Venam's 38) on :CORROSIVE_MIRE, where
# Venoshock is always doubled on grounded targets. v1: the Moon Market rematch after Gym 16 (Ch17) on :NEW_MOON.
X("Ch7 Mirefen graffiti ring (220) - Riot Punk Zara, optional street rival", "PUNK_ZARA", "Zara", 0, 37,
  "Tsk. Alright, null-kid, you've got bite! Next time I'm bringing the full amp stack!", [
    P("GRAFAIAI", 36, "POISONTOUCH", "SITRUSBERRY", "JOLLY", "POISONJAB,UTURN,FLATTER,SLASH", "A", nick="Stencil",
      hard={"ab": "PRANKSTER", "moves": "POISONJAB,UTURN,TAUNT,SLASH"}),
    P("GRIMER", 35, "POISONTOUCH", "BLACKSLUDGE", "ADAMANT", "CRUNCH,POISONFANG,SHADOWSNEAK,MINIMIZE", "HA", form=1,
      casual={"moves": "BITE,POISONFANG,SHADOWSNEAK,HARDEN"}),
    P("OBSTAGOON", 36, "GUTS", "FLAMEORB", "JOLLY", "FACADE,NIGHTSLASH,OBSTRUCT,SNARL", "A", only="nocasual",
      hard={"moves": "FACADE,KNOCKOFF,OBSTRUCT,CROSSCHOP"}),
    P("TOXTRICITY", 37, "PUNKROCK", "SITRUSBERRY", "MODEST", "DISCHARGE,VENOSHOCK,SNARL,SCREECH", "S", nick="Voltage",
      hard={"item": "THROATSPRAY", "moves": "DISCHARGE,VENOSHOCK,SNARL,NOBLEROAR"},
      casual={"moves": "SHOCKWAVE,VENOSHOCK,SNARL,SCREECH"}),   # two levels down: Discharge comes at 36
])
X("Ch17 Moon Market graffiti ring (423) - Riot Punk Zara, rematch", "PUNK_ZARA", "Zara", 1, 77,
  "Ha! STILL can't touch you. Go wreck Voss's stage. I'll hold the Sump wall.", [
    P("GRAFAIAI", 75, "PRANKSTER", "FOCUSSASH", "JOLLY", "GUNKSHOT,KNOCKOFF,PARTINGSHOT,TAUNT", "A", nick="Stencil",
      casual={"item": "SITRUSBERRY"}),
    P("SCRAFTY", 75, "INTIMIDATE", "LEFTOVERS", "CAREFUL", "DRAINPUNCH,KNOCKOFF,BULKUP,FAKEOUT", "SPD", only="nocasual"),
    P("OBSTAGOON", 76, "GUTS", "FLAMEORB", "JOLLY", "FACADE,KNOCKOFF,OBSTRUCT,CLOSECOMBAT", "A"),
    P("MUK", 76, "POISONTOUCH", "BLACKSLUDGE", "ADAMANT", "KNOCKOFF,POISONJAB,SHADOWSNEAK,CURSE", "HA", form=1),
    P("TOXTRICITY", 77, "PUNKROCK", "THROATSPRAY", "MODEST", "OVERDRIVE,SLUDGEBOMB,BOOMBURST,SNARL", "S", nick="Voltage",
      hard={"moves": "OVERDRIVE,SLUDGEBOMB,BOOMBURST,VOLTSWITCH"}, casual={"item": "SITRUSBERRY"}),
])

# =====================================================================================================================
# CH16-CH21 STORY FIGHTS, THE GROUNDS LADDER AND THE WARDEN'S GAUNTLET (2026-11-25; story/35_SCRIPT_CH16.md ..
# story/41_SCRIPT_POSTGAME.md). New trainer types: SUMP_BARON, GILDER_AUTOMATON, THORNGUARD, THORNWATCH,
# ISENMAR_TRENCHER, ISENMAR_HIRDMAN, ASHKAAR_EMBER_RIDER and the twelve Ladder classes (pbs/trainer_types.txt).
# Check the scripts against PBS with `python3 -I tools/check_script_trainers.py`.
# Levels are the scripts' (at or under the chapter cap); `cap` below is the player's real level cap at that point, so
# Hard is +1. No legendaries or mythicals on any of these. Casual drops a Pokemon and the nastiest tool; Hard adds one
# Pokemon and the sharper sets.
# =====================================================================================================================
# --- Ch16, Interlude IV: the player is Wenlow (Amoonguss / Swalot / Gastrodon, Lv 62) on Mirefen's stilt-walks --------
# CORROSIVE_MIRE: Poison x1.5, Poison hits Steel, Fire x1.3 and every Fire attack scorches the grounded foes (two burn
# the gas off -> Wasteland). The officers' hounds bring the fire; Wenlow's Gastrodon is the answer to both squads. No Bag
# (Wenlow has three Pokemon and no Bag of his own), cap 62: nothing here is above his party.
S("Ch16 Interlude IV - Officer Grane on the stilt-walks (field :CORROSIVE_MIRE; the player fights as Wenlow, Lv 62). "
  "Houndoom's fire lights the marsh gas (x1.3, and it scorches Wenlow's side); Smog is x2 in the mire.",
  "MERIDIAN_DIRECTORATE", "Grane", 0, 62, "Noted, medic. Your name goes on the list.", [
    P("MIGHTYENA", 60, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "CRUNCH,PLAYROUGH,ICEFANG,ROAR", "A",
      hard={"ab": "MOXIE", "moves": "CRUNCH,PLAYROUGH,ICEFANG,SUCKERPUNCH"}),
    P("HOUNDOOM", 61, "FLASHFIRE", "SITRUSBERRY", "TIMID", "FLAMETHROWER,DARKPULSE,SMOG,WILLOWISP", "S", only="nocasual",
      hard={"item": "CHARCOAL", "moves": "FLAMETHROWER,DARKPULSE,SLUDGEBOMB,WILLOWISP"}),
    P("MAGNEZONE", 62, "STURDY", "SITRUSBERRY", "MODEST", "THUNDERBOLT,FLASHCANNON,TRIATTACK,THUNDERWAVE", "BS",
      hard={"item": "AIRBALLOON"}, casual={"moves": "DISCHARGE,FLASHCANNON,TRIATTACK,THUNDERWAVE"}),
], nobag=True)
S("Ch16 Interlude IV - Officer Tull on the stilt-walks (field :CORROSIVE_MIRE; the player fights as Wenlow, Lv 62). "
  "His Muk is at home in the mud: Poison Touch gives +1 Attack on entry and the mire feeds it 1/16 a turn.",
  "MERIDIAN_DIRECTORATE", "Tull", 0, 62, "Medic. You're obstructing. There's a list.", [
    P("ARCANINE", 60, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "FIREFANG,CRUNCH,EXTREMESPEED,HOWL", "A",
      hard={"moves": "FLAREBLITZ,CRUNCH,EXTREMESPEED,WILDCHARGE"}),
    P("CORVIKNIGHT", 61, "PRESSURE", "SITRUSBERRY", "IMPISH", "DRILLPECK,IRONHEAD,SCARYFACE,ROOST", "BPD", only="nocasual",
      hard={"ab": "MIRRORARMOR", "item": "LEFTOVERS", "moves": "BRAVEBIRD,IRONHEAD,UTURN,ROOST"}),
    P("MUK", 62, "POISONTOUCH", "BLACKSLUDGE", "ADAMANT", "GUNKSHOT,PAYBACK,SHADOWSNEAK,SCREECH", "HA",
      hard={"moves": "GUNKSHOT,PAYBACK,SHADOWSNEAK,ICEPUNCH"},
      casual={"ab": "STENCH", "item": "SITRUSBERRY", "moves": "POISONJAB,PAYBACK,SHADOWSNEAK,SCREECH"}),
], nobag=True)

# --- Ch17: Underveil. The barricade tag double, Mother Gutter, the Terrace Warden --------------------------------------
# The barricade (420, :CORROSIVE_MIRE, "the Sump's mud"): PC + Mother Gutter vs Sergeant Mallory + Officer Kade.
# Gutter's three live on the mud (Poison x1.5, fed 1/16 a turn, Poison Touch +1 Attack on entry, Gunk Shot x1.2 and
# x1.25 accurate, and Poison hits the Directorate's Steel types). THE LINE'S PLAY: Arcanine's Flare Blitz is x1.3 on the
# marsh gas and scorches the PC's grounded side for 1/8; the second Fire attack burns the gas off (-> Wasteland) and
# takes the mud out from under her. Answer: knock Arcanine out first, or keep a Fire-proof lead beside her Toxapex.
S("Ch17 partner - Mother Gutter beside the PC at the first barricade (field :CORROSIVE_MIRE). One version: the same "
  "ally in every mode. Toxapex's Wide Guard covers the PC against spread moves; \"Collateral\" is the wall of tar.",
  "SUMP_BARON", "Mother Gutter", 17, 75, "Held. For now.", [
    P("SKUNTANK", 71, "AFTERMATH", "BLACKGLASSES", "ADAMANT", "NIGHTSLASH,POISONJAB,SUCKERPUNCH,PROTECT", "A", nick="Overdue"),
    P("TOXAPEX", 71, "REGENERATOR", "BLACKSLUDGE", "CALM", "SCALD,SLUDGEBOMB,WIDEGUARD,BANEFULBUNKER", "SD", nick="Arrears"),
    P("MUK", 72, "POISONTOUCH", "BLACKSLUDGE", "ADAMANT", "GUNKSHOT,BRICKBREAK,SHADOWSNEAK,PROTECT", "HA", nick="Collateral"),
], nobag="partner")
S("Ch17 - Sergeant Mallory, tag DOUBLE with Officer Kade vs the PC + Mother Gutter (field :CORROSIVE_MIRE). "
  "Transition play: two damaging Fire moves burn the marsh gas off (-> Wasteland); each one scorches the PC's side.",
  "MERIDIAN_DIRECTORATE", "Mallory", 0, 75, "Fall back to the second line. ...There's always a second line.", [
    P("ARCANINE", 71, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "FLAREBLITZ,EXTREMESPEED,WILDCHARGE,PROTECT", "A",
      hard={"item": "CHARCOAL", "moves": "FLAREBLITZ,EXTREMESPEED,CLOSECOMBAT,PROTECT"},
      casual={"moves": "FIREFANG,EXTREMESPEED,WILDCHARGE,PROTECT"}),
    # Hard only: Flash Fire drinks nothing here, but Heat Wave is the second Fire move on turn one.
    P("HOUNDOOM", 71, "FLASHFIRE", "FOCUSSASH", "TIMID", "HEATWAVE,DARKPULSE,SLUDGEBOMB,PROTECT", "S", only="hard"),
    # Mirror Armor turns Mabosstiff-style Intimidates and the PC's stat drops back; Tailwind for the pair.
    P("CORVIKNIGHT", 72, "MIRRORARMOR", "LEFTOVERS", "IMPISH", "BRAVEBIRD,IRONHEAD,TAILWIND,PROTECT", "BPD",
      casual={"ab": "PRESSURE", "item": "SITRUSBERRY", "moves": "DRILLPECK,IRONHEAD,TAILWIND,PROTECT"}),
], nobag=True)
S("Ch17 - Officer Kade, Mallory's tag partner (field :CORROSIVE_MIRE). Steel is no shelter on the mud: Poison hits "
  "Magnezone and Kingambit neutrally here.",
  "MERIDIAN_DIRECTORATE", "Kade", 0, 75, "They've got a Muk the size of the stair, Sergeant!", [
    P("MAGNEZONE", 71, "STURDY", "SITRUSBERRY", "MODEST", "THUNDERBOLT,FLASHCANNON,ELECTROWEB,PROTECT", "BS",
      hard={"item": "AIRBALLOON"}),
    P("KINGAMBIT", 71, "DEFIANT", "BLACKGLASSES", "ADAMANT", "KOWTOWCLEAVE,IRONHEAD,SUCKERPUNCH,PROTECT", "HA", only="hard"),
    P("MABOSSTIFF", 72, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "CRUNCH,PLAYROUGH,PSYCHICFANGS,PROTECT", "BA",
      hard={"ab": "STAKEOUT", "item": "BLACKGLASSES"}, casual={"ab": "GUARDDOG"}),
], nobag=True)
# The second line (425, the Barons' Stair): the fight the PC gets by standing between the shield wall and the lantern
# crowd (GO_INTO_THE_LINE, rebuilt 2026-12-06). One against two, and their order is "shields only, take it alive":
# Thunder Wave on both sides, False Swipe, Wide Guard. Winning it does not win anything: the rifle in the second rank
# ends the scene either way (setBattleRule("canLose")). No field: the stair is dry stone.
S("Ch17 - Shield-Captain Renn, the second line on the Barons' Stair (double with Bray, the PC alone; "
  "GO_INTO_THE_LINE). Shields: Wide Guard, Metal Burst, King's Shield; Magnezone's Thunder Wave to take the PC alive.",
  "MERIDIAN_DIRECTORATE", "Renn", 0, 75, "Hold the line. ...Hold. Who gave that order?", [
    P("BASTIODON", 72, "STURDY", "SITRUSBERRY", "IMPISH", "IRONHEAD,METALBURST,WIDEGUARD,PROTECT", "BPD"),
    P("AEGISLASH", 72, "STANCECHANGE", "SITRUSBERRY", "ADAMANT", "IRONHEAD,SHADOWSNEAK,SACREDSWORD,KINGSSHIELD", "HA",
      only="nocasual", hard={"item": "LEFTOVERS"}),
    P("MAGNEZONE", 73, "STURDY", "SITRUSBERRY", "MODEST", "THUNDERBOLT,FLASHCANNON,THUNDERWAVE,PROTECT", "BS",
      hard={"item": "AIRBALLOON"}, casual={"moves": "DISCHARGE,FLASHCANNON,THUNDERWAVE,PROTECT"}),
], nobag=True)
S("Ch17 - Shieldman Bray, Renn's partner on the second line (GO_INTO_THE_LINE). False Swipe is the order: alive.",
  "MERIDIAN_DIRECTORATE", "Bray", 0, 75, "Captain, that's the asset. They said alive!", [
    P("ARCANINE", 72, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "FLAREBLITZ,EXTREMESPEED,CRUNCH,PROTECT", "A",
      casual={"moves": "FIREFANG,EXTREMESPEED,CRUNCH,PROTECT"}),
    P("GALLADE", 72, "STEADFAST", "SITRUSBERRY", "JOLLY", "FALSESWIPE,PSYCHOCUT,CLOSECOMBAT,THUNDERWAVE", "A",
      hard={"item": "SCOPELENS"}),
    P("CORVIKNIGHT", 73, "PRESSURE", "SITRUSBERRY", "IMPISH", "DRILLPECK,IRONHEAD,TAILWIND,PROTECT", "BPD",
      only="nocasual", hard={"ab": "MIRRORARMOR", "item": "LEFTOVERS", "moves": "BRAVEBIRD,IRONHEAD,TAILWIND,PROTECT"}),
], nobag=True)
# "Mother Gutter's Ledger" (NA_GUTTER_DEBTS, the Moon Market 423): her own fight, Lv 73, "Muk-line". Both Muk, and
# the Sump's other tenants. Ledger nicknames. Built for the mud (set :CORROSIVE_MIRE in the event if the quest is fought
# on the Sump Docks); in the Moon Market's dark the Alolan Muk and Skuntank carry it instead.
S("Ch17 - Mother Gutter, \"Mother Gutter's Ledger\" (NA_GUTTER_DEBTS; single). Poison Touch Muk (+1 Attack on entry "
  "on the mire), Regenerator Toxapex; counterplay: Ground and Psychic, and Steel off the mud.",
  "SUMP_BARON", "Mother Gutter", 0, 75, "Hah! Paid in full. I'll write it down. I write everything down.", [
    P("MUK", 71, "POISONTOUCH", "BLACKSLUDGE", "ADAMANT", "KNOCKOFF,POISONJAB,SHADOWSNEAK,SCREECH", "HA", form=1,
      nick="Interest", hard={"moves": "KNOCKOFF,GUNKSHOT,SHADOWSNEAK,ROCKSLIDE"}),
    P("TOXAPEX", 72, "REGENERATOR", "BLACKSLUDGE", "BOLD", "SCALD,TOXIC,RECOVER,BANEFULBUNKER", "BPD", nick="Arrears",
      only="nocasual", hard={"item": "ROCKYHELMET", "moves": "SCALD,TOXIC,RECOVER,HAZE"}),
    P("GARBODOR", 72, "AFTERMATH", "ROCKYHELMET", "IMPISH", "GUNKSHOT,DRAINPUNCH,TOXICSPIKES,EXPLOSION", "BPD",
      nick="Writeoff", only="hard"),
    P("SKUNTANK", 72, "AFTERMATH", "BLACKGLASSES", "ADAMANT", "NIGHTSLASH,POISONJAB,SUCKERPUNCH,TAUNT", "A",
      nick="Overdue", hard={"item": "LIFEORB", "moves": "CRUNCH,POISONJAB,SUCKERPUNCH,PLAYROUGH"}),
    P("MUK", 73, "POISONTOUCH", "BLACKSLUDGE", "ADAMANT", "GUNKSHOT,FIREPUNCH,SHADOWSNEAK,BRICKBREAK", "HA",
      nick="Collateral", hard={"moves": "GUNKSHOT,FIREPUNCH,SHADOWSNEAK,CURSE"},
      casual={"ab": "STENCH", "moves": "POISONJAB,FIREPUNCH,SHADOWSNEAK,BRICKBREAK"}),
])
# The Terrace Warden (824 the Drowned Spires, :UNDERWATER, single): a trainer-boss with no trainer, "all Gilder-made".
# UNDERWATER: Water and Electric x1.5 (Electric never misses), non-Water Pokemon move at half Speed and their physical
# non-Water attacks do half. THE ENGINE: Golurk's Elemental Seed (+1 Speed, Aqua Ring, the holder becomes pure Water):
# three hundred years down here and it has adapted - full-power punches at full Speed, and No Guard. Klinklang's
# Discharge and Bronzong's Charge Beam ride the x1.5. Answer: Electric and Grass hit the adapted Golurk for double
# (Electric can't miss); bring your own Water types for Speed.
S("Ch17 - the Terrace Warden, a Gilder-machine Golurk and its works (field :UNDERWATER; single; no trainer, no Bag). "
  "Golurk holds an Elemental Seed: it becomes a pure Water type, so the deep neither slows it nor halves its fists.",
  "GILDER_AUTOMATON", "Terrace Warden", 0, 80, "(It kneels. Its eyes go out, one lamp at a time.)", [
    P("BRONZONG", 71, "LEVITATE", "SITRUSBERRY", "QUIET", "FLASHCANNON,EXTRASENSORY,CHARGEBEAM,CONFUSERAY", "HS", tr=True,
      only="nocasual", hard={"item": "LEFTOVERS", "moves": "TRICKROOM,FLASHCANNON,PSYCHIC,CHARGEBEAM"}),
    P("KLINKLANG", 72, "CLEARBODY", "MAGNET", "MODEST", "DISCHARGE,FLASHCANNON,CHARGEBEAM,METALSOUND", "HS",
      hard={"moves": "ZAPCANNON,FLASHCANNON,DISCHARGE,METALSOUND"},
      casual={"item": "SITRUSBERRY", "moves": "DISCHARGE,GEARGRIND,CHARGEBEAM,METALSOUND"}),
    # Hard only: a thousand Gilder coins that learned to walk. Make It Rain; Thunderbolt at x1.5.
    P("GHOLDENGO", 72, "GOODASGOLD", "SITRUSBERRY", "MODEST", "MAKEITRAIN,SHADOWBALL,THUNDERBOLT,RECOVER", "HS",
      nick="Tithe", only="hard"),
    P("GOLURK", 73, "NOGUARD", "ELEMENTALSEED", "ADAMANT", "DYNAMICPUNCH,EARTHQUAKE,SHADOWPUNCH,ICEPUNCH", "HA",
      hard={"moves": "DYNAMICPUNCH,EARTHQUAKE,POLTERGEIST,STONEEDGE"},
      casual={"ab": "IRONFIST", "item": "SITRUSBERRY", "moves": "SHADOWPUNCH,EARTHQUAKE,HAMMERARM,ICEPUNCH"}),
], nobag=True)

# --- Ch18: Captain Rowe at the Gloamwood Verge checkpoint (841, :FAIRY_TALE "the dusk"; single) --------------------
# FAIRY_TALE: Fairy and Dragon x1.5, Steel x1.3, blade moves x1.3 (Leaf Blade, Shadow Claw), spells (Magical Leaf x1.5).
# The Thornguard are Elowen's green: Tsareena's Play Rough is the Fairy x1.5 hit, Rillaboom's Grassy Terrain heals the
# squad and powers Drum Beating. Counterplay: Fire (it also hits as Dragon here), Flying, Poison.
S("Ch18 - Thornguard Captain Rowe, \"by royal order\" (field :FAIRY_TALE; single). Play Rough x1.5, blade moves x1.3; "
  "Rillaboom's Grassy Surge feeds the whole squad.",
  "THORNGUARD", "Captain Rowe", 0, 80, "Fine. Then twelve of us.", [
    P("TSAREENA", 75, "QUEENLYMAJESTY", "SITRUSBERRY", "JOLLY", "TROPKICK,PLAYROUGH,HIGHJUMPKICK,UTURN", "A",
      hard={"item": "LIFEORB", "moves": "POWERWHIP,PLAYROUGH,HIGHJUMPKICK,UTURN"},
      casual={"ab": "LEAFGUARD", "moves": "TROPKICK,PLAYROUGH,LOWSWEEP,UTURN"}),
    # Hard only: the thorn in the hedge. Technician Magical Leaf is a spell here (x1.5); Sludge Bomb for Fairies.
    P("ROSERADE", 76, "TECHNICIAN", "FOCUSSASH", "TIMID", "MAGICALLEAF,SLUDGEBOMB,SHADOWBALL,SLEEPPOWDER", "S", only="hard"),
    P("TREVENANT", 76, "NATURALCURE", "LEFTOVERS", "IMPISH", "HORNLEECH,SHADOWCLAW,WILLOWISP,LEECHSEED", "BPD",
      only="nocasual", hard={"ab": "HARVEST", "item": "SITRUSBERRY", "moves": "WOODHAMMER,POLTERGEIST,WILLOWISP,LEECHSEED"}),
    P("RILLABOOM", 77, "GRASSYSURGE", "MIRACLESEED", "ADAMANT", "DRUMBEATING,KNOCKOFF,HIGHHORSEPOWER,UTURN", "HA",
      hard={"item": "LIFEORB", "moves": "GRASSYGLIDE,WOODHAMMER,KNOCKOFF,HIGHHORSEPOWER"},
      casual={"ab": "OVERGROW", "item": "SITRUSBERRY"}),
])

# --- Ch19 "The Last Gate": the lines (story/38_SCRIPT_CH19.md), the Thornwatch duel, the Dominar's Toll -----------------
# The script's lines: a gauntlet through the side you did NOT back, then a partner double.
#   :back_ashkaar  -> 920 Isenmar's trench-lines: Trenchers Ulfa and Skarde (singles, Lv 83), then PC + Sigrun vs the
#                     Thane's Hirdmen Hjalmar + Torunn on :FROZEN_LAKE (the frozen sand), Lv 84.
#   :back_isenmar  -> 924 the Siege Camp's earthworks: Soldiers Garrok and Senna (singles, Lv 83), then PC + Marisol vs
#                     the Ember-Riders Vharn + Ashild on :DESERT, Lv 84.
#   :stand_between -> 925 the Steamline: Trencher Ulfa and Soldier Garrok (one a side, singles), then PC + Sigrun vs the
#                     mixed pair, Hirdman Styr + Ember-Rider Kessa, on :BLEED, Lv 84.
# (The older Rev 18 blocks - "Soldier" / "Captain" 0-2 on 920-926 - stay for the maps built from them, mapgen/layouts/
# war.py; when those maps are re-wired to the script they call the blocks below.)
# FROZEN_LAKE: Ice x1.5, Slush Rush / Ice Body work without hail, Aurora Veil works without hail, Thick Fat and Ice
# Scales +1 Defense on entry, priority strikes and spins slide (+1 Speed), Rapid Spin x1.5, Ice Spinner / Triple Axel
# x1.3; three Fire attacks, quakes or heavy blows crack it (-> Water Surface) and every Ice attack refreezes a crack.
# So Isenmar never quakes here, and Sigrun's Heat Wave is the crack. THE HIRDMEN'S ANSWER TO DRAGONS: Baxcalibur's
# Thermal Exchange drinks that Heat Wave (+1 Attack, no burn), Frosmoth's Wide Guard stops it, Milotic's Competitive
# turns Dreamwing's Intimidate into +2 Sp. Atk. The player's answer: single-target Fire and Fighting, Steel, and take
# Vanilluxe (the hail and the Veil) first.
def trencher(nm, lose, mons, note):
    S("Ch19 the lines - " + note, "ISENMAR_TRENCHER", nm, 0, 85, lose, mons, nobag=True)
trencher("Ulfa", "Dig in, they said. I dug. You walked round.", [
    # Slush Rush needs no hail on the frozen sand; Rapid Spin is x1.5 and slides (+1 Speed).
    P("SANDSLASH", 82, "SLUSHRUSH", "SITRUSBERRY", "ADAMANT", "ICICLECRASH,IRONHEAD,RAPIDSPIN,KNOCKOFF", "A", form=1,
      hard={"item": "LIFEORB", "moves": "TRIPLEAXEL,IRONHEAD,RAPIDSPIN,SWORDSDANCE"},
      casual={"moves": "ICICLECRASH,IRONHEAD,RAPIDSPIN,METALCLAW"}),
    P("CRABOMINABLE", 82, "IRONFIST", "SITRUSBERRY", "ADAMANT", "ICEHAMMER,CLOSECOMBAT,THUNDERPUNCH,STONEEDGE", "HA",
      only="nocasual"),
    P("MRRIME", 82, "SCREENCLEANER", "SITRUSBERRY", "MODEST", "FREEZEDRY,PSYCHIC,FOCUSBLAST,RAPIDSPIN", "S", only="hard"),
    # The whale the harpooners follow. Thick Fat: +1 Defense on entry here; Ice Spinner x1.3, Ice Shard slides.
    P("CETITAN", 83, "THICKFAT", "SITRUSBERRY", "ADAMANT", "ICESPINNER,LIQUIDATION,ICESHARD,PLAYROUGH", "HA",
      hard={"ab": "SLUSHRUSH", "moves": "ICESPINNER,LIQUIDATION,ICESHARD,BELLYDRUM"},
      casual={"moves": "AVALANCHE,LIQUIDATION,ICESHARD,BODYSLAM"}),
], "Isenmar Trencher Ulfa, first trench (map 920 the Rimed Sands, :FROZEN_LAKE; also the Isenmar side of the "
   "Steamline, 925 :BLEED, on :stand_between). Slush Rush without hail; Rapid Spin x1.5.")
trencher("Skarde", "The sand was warm when we got here. We fixed that. Didn't help.", [
    P("BARBARACLE", 82, "TOUGHCLAWS", "SITRUSBERRY", "ADAMANT", "RAZORSHELL,STONEEDGE,CROSSCHOP,POISONJAB", "A",
      only="nocasual", hard={"item": "WHITEHERB", "moves": "RAZORSHELL,STONEEDGE,CROSSCHOP,SHELLSMASH"}),
    # Aqua Jet is a priority strike: it slides (+1 Speed). Rock Slide freezes into ice boulders (also Ice).
    P("BEARTIC", 82, "SLUSHRUSH", "SITRUSBERRY", "ADAMANT", "ICICLECRASH,SUPERPOWER,AQUAJET,ROCKSLIDE", "A",
      hard={"item": "LIFEORB", "moves": "ICICLECRASH,SUPERPOWER,AQUAJET,SWORDSDANCE"}, casual={"ab": "SWIFTSWIM"}),
    P("ARCTOZOLT", 82, "SLUSHRUSH", "MAGNET", "NAIVE", "BOLTBEAK,ICICLECRASH,LOWKICK,FREEZEDRY", "MX", only="hard"),
    # Snow Warning: hail lasts 3 turns longer here and Blizzard cannot miss in it.
    P("ABOMASNOW", 83, "SNOWWARNING", "ICYROCK", "QUIET", "BLIZZARD,WOODHAMMER,ICESHARD,EARTHPOWER", "HS",
      casual={"ab": "SOUNDPROOF", "item": "SITRUSBERRY", "moves": "ICEBEAM,WOODHAMMER,ICESHARD,EARTHPOWER"}),
], "Isenmar Trencher Skarde, second trench (map 920, :FROZEN_LAKE). Snow Warning hail (+3 turns) for Blizzard and "
   "Slush Rush.")
def hirdman(nm, lose, mons, note):
    S("Ch19 the lines - " + note, "ISENMAR_HIRDMAN", nm, 0, 85, lose, mons, nobag=True)
hirdman("Hjalmar", "The Thane's shield. ...Cracked. Tell him it took two of you.", [
    # Aurora Veil works without hail on the frozen sand; Snow Warning brings the hail anyway (Blizzard spread).
    # Standard: Ice Body and Ice Beam (a spread Blizzard at x1.5 in its own hail won the fight alone); Hard has the hail.
    P("VANILLUXE", 83, "ICEBODY", "SITRUSBERRY", "MODEST", "AURORAVEIL,ICEBEAM,FREEZEDRY,PROTECT", "BS",
      hard={"ab": "SNOWWARNING", "item": "LIGHTCLAY", "moves": "AURORAVEIL,BLIZZARD,FREEZEDRY,PROTECT"},
      casual={"moves": "ICEBEAM,FREEZEDRY,FLASHCANNON,PROTECT"}),
    # Ice Scales: +1 Defense on entry here. Wide Guard is the drilled answer to Sigrun's Heat Wave; Tailwind.
    P("FROSMOTH", 83, "ICESCALES", "SITRUSBERRY", "MODEST", "BUGBUZZ,ICEBEAM,TAILWIND,WIDEGUARD", "BS", only="nocasual",
      hard={"moves": "BUGBUZZ,BLIZZARD,TAILWIND,WIDEGUARD"}),
    P("CRYOGONAL", 83, "LEVITATE", "SITRUSBERRY", "TIMID", "FREEZEDRY,FLASHCANNON,RAPIDSPIN,PROTECT", "S", only="hard"),
    # Thermal Exchange: a Fire hit is +1 Attack and it can't be burned. Ice Shard slides (+1 Speed).
    P("BAXCALIBUR", 84, "THERMALEXCHANGE", "SITRUSBERRY", "ADAMANT", "DRAGONCLAW,ICEFANG,ICESHARD,PROTECT", "A",
      hard={"item": "LOADEDDICE", "moves": "ICICLESPEAR,GLAIVERUSH,ICESHARD,PROTECT"}),
], "Thane's Hirdman Hjalmar, tag DOUBLE with Torunn vs the PC + Sigrun (map 920, :FROZEN_LAKE). The shield: Aurora "
   "Veil, Wide Guard, Thermal Exchange against the dragons' fire.")
hirdman("Torunn", "We drilled for dragons. Nobody drilled for you.", [
    # Competitive: Dreamwing's Intimidate is +2 Sp. Atk. Muddy Water is the spread.
    P("MILOTIC", 83, "COMPETITIVE", "SITRUSBERRY", "MODEST", "MUDDYWATER,ICEBEAM,RECOVER,PROTECT", "BS",
      hard={"item": "MYSTICWATER"}, casual={"ab": "MARVELSCALE", "moves": "WATERPULSE,ICEBEAM,RECOVER,PROTECT"}),
    P("EISCUE", 83, "ICEFACE", "SITRUSBERRY", "JOLLY", "ICICLECRASH,LIQUIDATION,BELLYDRUM,PROTECT", "A", only="hard"),
    # Hard only: a second Veil, and Moonblast for the dragons.
    P("NINETALES", 83, "SNOWWARNING", "LIGHTCLAY", "TIMID", "AURORAVEIL,BLIZZARD,MOONBLAST,PROTECT", "S", form=1, only="hard"),
    # The axe. Triple Axel is x1.3 on the ice (and x1.5 Ice); Ice Shard slides.
    P("WEAVILE", 84, "PRESSURE", "SITRUSBERRY", "JOLLY", "ICEPUNCH,KNOCKOFF,ICESHARD,PROTECT", "A",
      hard={"item": "LIFEORB", "moves": "TRIPLEAXEL,KNOCKOFF,ICESHARD,FAKEOUT"},
      casual={"moves": "ICEPUNCH,NIGHTSLASH,ICESHARD,PROTECT"}),
], "Thane's Hirdman Torunn, Hjalmar's tag partner (map 920, :FROZEN_LAKE). The axe: Competitive Milotic punishes "
   "Intimidate; Hard's Weavile has Triple Axel (x1.3 on the ice). Standard is five between the pair, Ice Beam for "
   "Blizzard and Ice Fang / Ice Punch for the big Ice attacks: Ice is x1.5 here and Sigrun's dragons are 4x weak "
   "(harness, a typical six: 0 of 12 with six foes and the hail Blizzard, 7 of 18 like this).")
hirdman("Styr", "North and east agree on one thing, and it's you. ...It was you.", [
    # BLEED: attacks that don't match the user's type are x1.2, so this side is all coverage.
    P("STARMIE", 83, "NATURALCURE", "SITRUSBERRY", "TIMID", "HYDROPUMP,ICEBEAM,THUNDERBOLT,PROTECT", "S",
      hard={"ab": "ANALYTIC", "item": "EXPERTBELT"}),
    P("FROSLASS", 83, "CURSEDBODY", "SITRUSBERRY", "TIMID", "ICEBEAM,SHADOWBALL,THUNDERBOLT,PROTECT", "S", only="nocasual",
      hard={"item": "FOCUSSASH", "moves": "ICEBEAM,SHADOWBALL,ICYWIND,DESTINYBOND"}),
    # Thick Fat for a borrowed Volcanic.
    P("MAMOSWINE", 83, "THICKFAT", "SITRUSBERRY", "ADAMANT", "ICICLECRASH,HIGHHORSEPOWER,ICESHARD,PROTECT", "A", only="hard"),
    P("BASCULEGION", 84, "ADAPTABILITY", "SITRUSBERRY", "ADAMANT", "WAVECRASH,PSYCHICFANGS,ICEFANG,PROTECT", "A",
      hard={"item": "MYSTICWATER", "moves": "WAVECRASH,PHANTOMFORCE,ICEFANG,PROTECT"},
      casual={"ab": "SWIFTSWIM", "moves": "LIQUIDATION,PSYCHICFANGS,ICEFANG,PROTECT"}),
], "Thane's Hirdman Styr, the mixed pair: tag DOUBLE with Ember-Rider Kessa vs the PC + Sigrun on the Steamline "
   "(map 925, :BLEED; :stand_between). Off-type attacks are x1.2 in the Bleed: coverage sets.")
# DESERT (924; the script fights the earthworks and the partner double on the dunes): Ground and Fire x1.2, Water x0.8
# and Ice x0.75 until rain soaks the sand (-> Superbloom: the nerfs lift, Grass x1.5, Chlorophyll on); Sand Rush, Sand
# Force and Solar Power work without weather; Scorching Sands x1.5; sandstorm lasts 3 turns longer and bakes a Superbloom
# back. THE EMBER-RIDERS' ANSWER TO THE SEA: Dracozolt's Sand Rush Bolt Beak (it always moves first, so it is always
# doubled) into Marisol's Water types, and Tyranitar's Sand Stream to bake her bloom dry. The player's answer: Ground
# (Bolt Beak can't touch it), and knock out Tyranitar before Marisol's Rain Dance goes up.
def ashkaar(nm, lose, mons, note):
    S("Ch19 the lines - " + note, "ASHKAAR_SOLDIER", nm, 0, 85, lose, mons, nobag=True)
ashkaar("Garrok", "The earthworks hold. I don't. Tell the Dominar the first part.", [
    P("DARMANITAN", 82, "SHEERFORCE", "SITRUSBERRY", "JOLLY", "FLAREBLITZ,ROCKSLIDE,EARTHQUAKE,UTURN", "A",
      hard={"item": "LIFEORB", "moves": "FLAREBLITZ,ROCKSLIDE,EARTHQUAKE,SUPERPOWER"},
      casual={"moves": "FIREPUNCH,ROCKSLIDE,BULLDOZE,UTURN"}),
    # Sand Stream: the storm lasts 3 turns longer on the dunes.
    P("GIGALITH", 82, "SANDSTREAM", "SMOOTHROCK", "ADAMANT", "STONEEDGE,EARTHQUAKE,HEAVYSLAM,STEALTHROCK", "HA",
      only="nocasual", hard={"moves": "STONEEDGE,EARTHQUAKE,HEAVYSLAM,EXPLOSION"}),
    # Hard only: Solar Power is free on the dunes; Solar Beam x1.5. The Electric answer to Isenmar's Water.
    P("HELIOLISK", 82, "SOLARPOWER", "SITRUSBERRY", "TIMID", "THUNDERBOLT,SOLARBEAM,DRAGONPULSE,VOLTSWITCH", "S", only="hard"),
    P("SALAZZLE", 83, "CORROSION", "SITRUSBERRY", "TIMID", "FLAMETHROWER,SLUDGEWAVE,DRAGONPULSE,ENCORE", "S",
      hard={"item": "FOCUSSASH", "moves": "FLAMETHROWER,SLUDGEWAVE,DRAGONPULSE,NASTYPLOT"},
      casual={"moves": "INCINERATE,SLUDGEBOMB,DRAGONPULSE,ENCORE"}),
], "Ashkaar Soldier Garrok, first earthwork (map 924 the Siege Camp, :DESERT; also the Ashkaar side of the "
   "Steamline, 925 :BLEED, on :stand_between). Fire and Ground x1.2 on the sand.")
ashkaar("Senna", "Second gate. ...Open, apparently.", [
    P("HOUNDOOM", 82, "FLASHFIRE", "SITRUSBERRY", "TIMID", "FLAMETHROWER,DARKPULSE,SLUDGEBOMB,WILLOWISP", "S",
      hard={"item": "LIFEORB", "moves": "FIREBLAST,DARKPULSE,SLUDGEBOMB,NASTYPLOT"}),
    # Sand Rush works without a storm here.
    P("LYCANROC", 82, "SANDRUSH", "SITRUSBERRY", "JOLLY", "STONEEDGE,ACCELEROCK,DRILLRUN,PSYCHICFANGS", "A", only="nocasual",
      hard={"item": "LIFEORB", "moves": "STONEEDGE,ACCELEROCK,DRILLRUN,SWORDSDANCE"}),
    P("ARCHEOPS", 82, "DEFEATIST", None, "JOLLY", "ROCKSLIDE,ACROBATICS,EARTHQUAKE,UTURN", "A", only="hard"),
    # An Ashkaar knight. Scorching Sands is x1.5 on the dunes.
    P("ARMAROUGE", 83, "FLASHFIRE", "SITRUSBERRY", "MODEST", "ARMORCANNON,PSYSHOCK,SCORCHINGSANDS,AURASPHERE", "S",
      hard={"item": "LIFEORB"}, casual={"moves": "FLAMETHROWER,PSYSHOCK,SCORCHINGSANDS,AURASPHERE"}),
], "Ashkaar Soldier Senna, second earthwork (map 924, :DESERT). Sand Rush Lycanroc; Armarouge's Scorching Sands x1.5.")
def rider(nm, lose, mons, note):
    S("Ch19 the lines - " + note, "ASHKAAR_EMBER_RIDER", nm, 0, 85, lose, mons, nobag=True)
rider("Vharn", "She brought the sea to a desert. ...And it stayed.", [
    P("CYCLIZAR", 83, "REGENERATOR", "SITRUSBERRY", "JOLLY", "DOUBLEEDGE,DRAGONCLAW,KNOCKOFF,PROTECT", "A",
      hard={"item": "SILKSCARF", "moves": "DOUBLEEDGE,DRAGONCLAW,KNOCKOFF,TAUNT"},
      casual={"ab": "SHEDSKIN", "moves": "BODYSLAM,DRAGONCLAW,KNOCKOFF,PROTECT"}),
    # Power Whip is for Marisol's Water types.
    P("CENTISKORCH", 83, "FLASHFIRE", "SITRUSBERRY", "ADAMANT", "FIRELASH,POWERWHIP,KNOCKOFF,PROTECT", "HA", only="nocasual",
      hard={"item": "CHARCOAL", "moves": "FIRELASH,POWERWHIP,LEECHLIFE,PROTECT"}),
    # Hard only: Chlorophyll is on in Marisol's Superbloom (and its Grass is x1.5 there): her rain makes it faster.
    P("SCOVILLAIN", 83, "CHLOROPHYLL", "SITRUSBERRY", "MODEST", "FLAMETHROWER,ENERGYBALL,RAGEPOWDER,PROTECT", "S", only="hard"),
    # Sand Stream (3 turns longer here) bakes a Superbloom back to dunes and switches Dracozolt's Sand Rush on twice over.
    P("TYRANITAR", 84, "SANDSTREAM", "SITRUSBERRY", "ADAMANT", "ROCKSLIDE,CRUNCH,LOWKICK,PROTECT", "HA",
      hard={"item": "SMOOTHROCK", "moves": "ROCKSLIDE,CRUNCH,FIREPUNCH,PROTECT"},
      casual={"ab": "UNNERVE", "moves": "ROCKSLIDE,CRUNCH,BRICKBREAK,PROTECT"}),
], "Ember-Rider Vharn, tag DOUBLE with Ashild vs the PC + Marisol (map 924, :DESERT). Tyranitar's sandstorm bakes "
   "Marisol's Superbloom dry.")
rider("Ashild", "My mount's still standing. I'm the one who fell off.", [
    # Sand Rush without weather on the dunes: Bolt Beak moves first, so it is doubled, into a Water team.
    P("DRACOZOLT", 83, "SANDRUSH", "SITRUSBERRY", "ADAMANT", "BOLTBEAK,DRAGONCLAW,FIREFANG,PROTECT", "A",
      hard={"item": "MAGNET", "moves": "BOLTBEAK,DRAGONCLAW,HIGHHORSEPOWER,PROTECT"},
      casual={"ab": "VOLTABSORB", "moves": "THUNDERPUNCH,DRAGONCLAW,FIREFANG,PROTECT"}),
    P("CERULEDGE", 83, "FLASHFIRE", "SITRUSBERRY", "ADAMANT", "BITTERBLADE,SHADOWCLAW,PSYCHOCUT,PROTECT", "A", only="nocasual",
      hard={"item": "LIFEORB", "moves": "BITTERBLADE,POLTERGEIST,CLOSECOMBAT,PROTECT"}),
    P("VOLCARONA", 83, "FLAMEBODY", "SITRUSBERRY", "TIMID", "QUIVERDANCE,HEATWAVE,BUGBUZZ,PROTECT", "S", only="hard"),
    # A Hisuian Arcanine, Fire and Rock: Ashkaar's two colours. Rock Head: no recoil.
    P("ARCANINE", 84, "ROCKHEAD", "SITRUSBERRY", "ADAMANT", "FLAREBLITZ,ROCKSLIDE,EXTREMESPEED,PROTECT", "A", form=1,
      hard={"item": "HARDSTONE", "moves": "FLAREBLITZ,HEADSMASH,EXTREMESPEED,PROTECT"},
      casual={"ab": "INTIMIDATE", "moves": "FIREFANG,ROCKSLIDE,EXTREMESPEED,PROTECT"}),
], "Ember-Rider Ashild, Vharn's tag partner (map 924, :DESERT). The engine: Sand Rush Dracozolt's Bolt Beak.")
rider("Kessa", "You stood between. So we both had something to aim at.", [
    # BLEED: off-type attacks x1.2 (Drill Run, Wild Charge).
    P("RAPIDASH", 83, "FLASHFIRE", "SITRUSBERRY", "JOLLY", "FLAREBLITZ,DRILLRUN,WILDCHARGE,PROTECT", "A",
      hard={"item": "LIFEORB", "moves": "FLAREBLITZ,HIGHHORSEPOWER,WILDCHARGE,PROTECT"},
      casual={"moves": "FLAMEWHEEL,DRILLRUN,WILDCHARGE,PROTECT"}),
    P("ALTARIA", 83, "NATURALCURE", "SITRUSBERRY", "MODEST", "DRAGONPULSE,DAZZLINGGLEAM,FLAMETHROWER,PROTECT", "BS",
      only="nocasual", hard={"ab": "CLOUDNINE", "moves": "DRAGONPULSE,DAZZLINGGLEAM,FLAMETHROWER,TAILWIND"}),
    P("MAGMORTAR", 83, "FLAMEBODY", "SITRUSBERRY", "MODEST", "HEATWAVE,THUNDERBOLT,FOCUSBLAST,PROTECT", "S", only="hard"),
    P("GOODRA", 84, "SAPSIPPER", "SITRUSBERRY", "MODEST", "DRAGONPULSE,FLAMETHROWER,THUNDERBOLT,PROTECT", "BS",
      hard={"item": "ASSAULTVEST", "moves": "DRACOMETEOR,FLAMETHROWER,THUNDERBOLT,SLUDGEBOMB"},
      casual={"moves": "DRAGONPULSE,FLAMETHROWER,WATERPULSE,PROTECT"}),
], "Ember-Rider Kessa, the mixed pair: Hirdman Styr's tag partner on the Steamline (map 925, :BLEED; :stand_between).")
# The Dominar's Toll (892, the Pilgrim Road; after Gym 18, so the player's cap is the Festival's 90): "It's always a
# battle. It's a very old toll." An officer's four, Lv 82-84, no Bag.
S("Ch19 - the Dominar's Toll, the pass-guard (map 892; single). Ashkaar's colours: Fire, Dragon, Rock, and the "
  "Dominar's steel.",
  "ASHKAAR_OFFICER", "Orrin", 0, 90, "Toll's paid. ...Habit. Go on through.", [
    P("PYROAR", 82, "UNNERVE", "SITRUSBERRY", "TIMID", "HYPERVOICE,FLAMETHROWER,DARKPULSE,NOBLEROAR", "S",
      hard={"item": "LIFEORB", "moves": "HYPERVOICE,FIREBLAST,DARKPULSE,WILLOWISP"}),
    P("TYRANTRUM", 83, "ROCKHEAD", "SITRUSBERRY", "ADAMANT", "HEADSMASH,DRAGONCLAW,EARTHQUAKE,CRUNCH", "A", only="nocasual",
      hard={"moves": "HEADSMASH,DRAGONCLAW,EARTHQUAKE,DRAGONDANCE"}),
    P("FLYGON", 83, "LEVITATE", "SITRUSBERRY", "JOLLY", "EARTHQUAKE,DRAGONCLAW,STONEEDGE,UTURN", "A", only="hard"),
    P("ARCHALUDON", 83, "STAMINA", "SITRUSBERRY", "MODEST", "FLASHCANNON,DRAGONPULSE,BODYPRESS,THUNDERWAVE", "BS",
      hard={"item": "LEFTOVERS", "moves": "FLASHCANNON,DRAGONPULSE,BODYPRESS,STEALTHROCK"},
      casual={"moves": "FLASHCANNON,DRAGONPULSE,BODYPRESS,METALSOUND"}),
    P("CHARIZARD", 84, "BLAZE", "SITRUSBERRY", "TIMID", "FLAMETHROWER,AIRSLASH,DRAGONPULSE,ROOST", "S",
      hard={"ab": "SOLARPOWER", "item": "LIFEORB", "moves": "FIREBLAST,AIRSLASH,DRAGONPULSE,FOCUSBLAST"},
      casual={"moves": "FLAMETHROWER,AIRSLASH,DRAGONPULSE,SCARYFACE"}),
], nobag=True)
# The Thornwatch duel (870, optional): the watch-captain's spar, Lv 82. The hedge and the bell: thorns, a bell, and the
# orchard-dragon of the Elowen-Ashkaar border. Hard: Shiftry's Tailwind switches on Brambleghast's Wind Rider (+1 Attack).
S("Ch19 optional - the Thornwatch duel: Watch-Captain Brome's spar (map 870; single; no Bag).",
  "THORNWATCH", "Brome", 0, 85, "Three hundred years of ringing that bell, and you're the first thing worth ringing it for.", [
    P("BRONZONG", 80, "LEVITATE", "SITRUSBERRY", "RELAXED", "GYROBALL,ZENHEADBUTT,CONFUSERAY,STEALTHROCK", "PD", tr=True,
      hard={"item": "LEFTOVERS", "moves": "GYROBALL,BODYPRESS,TRICKROOM,STEALTHROCK"}),
    P("BRAMBLEGHAST", 80, "WINDRIDER", "SITRUSBERRY", "JOLLY", "POWERWHIP,SHADOWSNEAK,RAPIDSPIN,SPIKES", "A", only="nocasual",
      hard={"item": "FOCUSSASH", "moves": "POWERWHIP,POLTERGEIST,RAPIDSPIN,SPIKES"}),
    P("SHIFTRY", 81, "CHLOROPHYLL", "SITRUSBERRY", "JOLLY", "LEAFBLADE,KNOCKOFF,SUCKERPUNCH,TAILWIND", "A", only="hard"),
    P("FERROTHORN", 81, "IRONBARBS", "ROCKYHELMET", "RELAXED", "POWERWHIP,GYROBALL,LEECHSEED,THUNDERWAVE", "BPD",
      casual={"item": "SITRUSBERRY", "moves": "POWERWHIP,GYROBALL,INGRAIN,THUNDERWAVE"}),
    P("HYDRAPPLE", 82, "REGENERATOR", "SITRUSBERRY", "MODEST", "FICKLEBEAM,GIGADRAIN,EARTHPOWER,RECOVER", "BS",
      nick="Windfall", hard={"item": "LEFTOVERS", "moves": "FICKLEBEAM,GIGADRAIN,EARTHPOWER,NASTYPLOT"},
      casual={"ab": "SUPERSWEETSYRUP", "moves": "DRAGONPULSE,GIGADRAIN,EARTHPOWER,SYRUPBOMB"}),
], nobag=True)

# --- Ch20: the Grounds Ladder (Day 3; story/39_SCRIPT_CH20.md "Rosters") --------------------------------------------
# Twelve open challengers, one or two a kingdom, two Pokemon each (Hard three), Lv 87-90 under the Festival cap of 90,
# no Bag; each fights in their kingdom's pavilion on that kingdom's field. Rungs in kingdom order, levels climbing.
LADDER = []
def rung(tt, nm, field, who, lose, mons):
    LADDER.append((tt, nm))
    S("Ch20 Grounds Ladder, rung %d - %s (pavilion field :%s)" % (len(LADDER), who, field), tt, nm, 0, 90, lose, mons, nobag=True)
rung("WEAVER", "Maud", "SILKWOOD", "a Briarwick weaver (Elowen). Swarm is always on in the silk and Bug is x1.5; String Shot never misses",
     "Dropped a stitch. Only the one. It was the important one.", [
    P("SPIDOPS", 87, "INSOMNIA", "SITRUSBERRY", "IMPISH", "LUNGE,KNOCKOFF,STICKYWEB,SILKTRAP", "BPD",
      hard={"ab": "STAKEOUT", "moves": "FIRSTIMPRESSION,KNOCKOFF,STICKYWEB,CIRCLETHROW"},
      casual={"moves": "LUNGE,THROATCHOP,STRINGSHOT,SILKTRAP"}),
    P("ARIADOS", 87, "SWARM", "FOCUSSASH", "ADAMANT", "LEECHLIFE,POISONJAB,SUCKERPUNCH,TOXICTHREAD", "A", only="hard"),
    P("LEAVANNY", 88, "SWARM", "SITRUSBERRY", "JOLLY", "XSCISSOR,LEAFBLADE,SHADOWCLAW,STRINGSHOT", "A",
      hard={"item": "LIFEORB", "moves": "XSCISSOR,LEAFBLADE,KNOCKOFF,SWORDSDANCE"}),
])
rung("HARPOONER", "Sten", "FROZEN_LAKE", "a Rimeholt harpooner (Isenmar). Rapid Spin x1.5 and it slides; Aqua Jet slides",
     "Clean miss. First one since the thaw.", [
    P("DHELMISE", 87, "STEELWORKER", "SITRUSBERRY", "ADAMANT", "ANCHORSHOT,POWERWHIP,PHANTOMFORCE,RAPIDSPIN", "HA",
      hard={"item": "ASSAULTVEST", "moves": "ANCHORSHOT,POWERWHIP,POLTERGEIST,RAPIDSPIN"},
      casual={"moves": "ANCHORSHOT,SHADOWCLAW,RAPIDSPIN,WHIRLPOOL"}),
    P("CLAWITZER", 87, "MEGALAUNCHER", "SITRUSBERRY", "MODEST", "WATERPULSE,AURASPHERE,DARKPULSE,ICEBEAM", "HS", only="hard"),
    P("OVERQWIL", 88, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "BARBBARRAGE,CRUNCH,LIQUIDATION,AQUAJET", "A",
      hard={"item": "LIFEORB", "moves": "BARBBARRAGE,CRUNCH,LIQUIDATION,SWORDSDANCE"}),
])
rung("STREAMER", "Kiri", "NEON_GRID", "a Lumen streamer (Zenith). Electric x1.3 on the live board",
     "Chat. Chat, do NOT clip that.", [
    P("BELLIBOLT", 87, "ELECTROMORPHOSIS", "SITRUSBERRY", "MODEST", "THUNDERBOLT,MUDDYWATER,ACIDSPRAY,SLACKOFF", "BS",
      hard={"item": "LEFTOVERS"}, casual={"ab": "STATIC", "moves": "DISCHARGE,MUDDYWATER,ACIDSPRAY,SLACKOFF"}),
    # Hard only: the camera drone.
    P("VIKAVOLT", 87, "LEVITATE", "SITRUSBERRY", "MODEST", "THUNDERBOLT,BUGBUZZ,ENERGYBALL,STICKYWEB", "BS", only="hard"),
    P("PAWMOT", 88, "VOLTABSORB", "SITRUSBERRY", "JOLLY", "DOUBLESHOCK,CLOSECOMBAT,ICEPUNCH,MACHPUNCH", "A",
      hard={"ab": "IRONFIST", "moves": "DOUBLESHOCK,CLOSECOMBAT,ICEPUNCH,REVIVALBLESSING"},
      casual={"moves": "THUNDERPUNCH,CLOSECOMBAT,ICEPUNCH,MACHPUNCH"}),
])
rung("FOREMAN", "Dunmore", "FACTORY", "a Cogsworth foreman (Zenith). Iron Head x1.5 on the works floor",
     "Shift's over. Somebody sign my card.", [
    P("REVAVROOM", 87, "OVERCOAT", "SITRUSBERRY", "ADAMANT", "IRONHEAD,GUNKSHOT,HIGHHORSEPOWER,SPINOUT", "A",
      hard={"ab": "FILTER", "moves": "IRONHEAD,GUNKSHOT,HIGHHORSEPOWER,SHIFTGEAR"},
      casual={"moves": "IRONHEAD,POISONJAB,BULLDOZE,SCREECH"}),
    P("AGGRON", 87, "ROCKHEAD", "SITRUSBERRY", "ADAMANT", "HEADSMASH,IRONHEAD,EARTHQUAKE,ICEPUNCH", "HA", only="hard"),
    P("COPPERAJAH", 88, "SHEERFORCE", "SITRUSBERRY", "ADAMANT", "IRONHEAD,HIGHHORSEPOWER,ROCKSLIDE,PLAYROUGH", "HA",
      hard={"item": "LIFEORB"}, casual={"ab": "HEAVYMETAL", "moves": "IRONHEAD,BULLDOZE,ROCKSLIDE,PLAYROUGH"}),
])
rung("MOON_BROKER", "Silas", "NEW_MOON", "a Moon Market broker (Nadir). Dark is at home under the New Moon",
     "Well. That's my margin gone.", [
    P("PERSIAN", 88, "FURCOAT", "SITRUSBERRY", "TIMID", "DARKPULSE,POWERGEM,THUNDERBOLT,PARTINGSHOT", "S", form=1,
      hard={"item": "LEFTOVERS", "moves": "DARKPULSE,POWERGEM,NASTYPLOT,PARTINGSHOT"},
      casual={"ab": "TECHNICIAN", "moves": "DARKPULSE,POWERGEM,PAYDAY,SNARL"}),
    P("MALAMAR", 88, "CONTRARY", "SITRUSBERRY", "ADAMANT", "SUPERPOWER,KNOCKOFF,PSYCHOCUT,LIQUIDATION", "BA", only="hard"),
    P("GHOLDENGO", 89, "GOODASGOLD", "SITRUSBERRY", "MODEST", "MAKEITRAIN,SHADOWBALL,THUNDERBOLT,RECOVER", "BS",
      nick="Margin", hard={"item": "LEFTOVERS", "moves": "MAKEITRAIN,SHADOWBALL,FOCUSBLAST,NASTYPLOT"},
      casual={"moves": "FLASHCANNON,SHADOWBALL,THUNDERBOLT,RECOVER"}),
])
rung("WYRM_RIDER", "Tova", "DRAGONS_DEN", "a Wyrmrest rider (Ashkaar). Dragon is at home in the Den",
     "Sigrun'll hear I lost before I've landed. Worth it.", [
    P("FLYGON", 88, "LEVITATE", "SITRUSBERRY", "JOLLY", "DRAGONCLAW,EARTHQUAKE,STONEEDGE,UTURN", "A",
      hard={"item": "LUMBERRY", "moves": "DRAGONCLAW,EARTHQUAKE,STONEEDGE,DRAGONDANCE"},
      casual={"moves": "DRAGONCLAW,BULLDOZE,ROCKSLIDE,UTURN"}),
    P("DRACOVISH", 88, "STRONGJAW", "SITRUSBERRY", "ADAMANT", "FISHIOUSREND,PSYCHICFANGS,CRUNCH,DRAGONRUSH", "A", only="hard"),
    P("GARCHOMP", 89, "ROUGHSKIN", "SITRUSBERRY", "JOLLY", "DRAGONCLAW,EARTHQUAKE,FIREFANG,STONEEDGE", "A",
      hard={"item": "LIFEORB", "moves": "SCALESHOT,EARTHQUAKE,STONEEDGE,SWORDSDANCE"},
      casual={"moves": "DRAGONCLAW,BULLDOZE,FIREFANG,ROCKSLIDE"}),
])
rung("LAMP_RUNNER", "Tansy", "CRYSTAL_CAVERN", "a Cragholm lamp-runner, Pip's rival (Ossaria). Light moves keep the cavern lit: Power Gem, Signal Beam, Dazzling Gleam",
     "Tell Pip I got to rung seven. Tell him LOUDLY.", [
    P("AMPHAROS", 88, "STATIC", "SITRUSBERRY", "MODEST", "THUNDERBOLT,POWERGEM,SIGNALBEAM,THUNDERWAVE", "BS",
      hard={"item": "LIFEORB", "moves": "THUNDERBOLT,POWERGEM,FOCUSBLAST,VOLTSWITCH"},
      casual={"moves": "DISCHARGE,POWERGEM,SIGNALBEAM,CONFUSERAY"}),
    P("GARGANACL", 88, "PURIFYINGSALT", "LEFTOVERS", "CAREFUL", "SALTCURE,BODYPRESS,RECOVER,IRONDEFENSE", "SPD", only="hard"),
    P("GLIMMORA", 89, "TOXICDEBRIS", "SITRUSBERRY", "MODEST", "POWERGEM,SLUDGEWAVE,EARTHPOWER,DAZZLINGGLEAM", "S",
      hard={"item": "FOCUSSASH", "moves": "POWERGEM,SLUDGEWAVE,EARTHPOWER,SPIKYSHIELD"},
      casual={"moves": "POWERGEM,SLUDGEBOMB,MUDSHOT,DAZZLINGGLEAM"}),
])
rung("WELL_KEEPER", "Nasim", "DESERT", "a Duneholt well-keeper (Ossaria). Water Absorb at the well; Scorching Sands x1.5; Shore Up also gives +1 Defense",
     "The well's still full. That's the only score I keep.", [
    P("CLODSIRE", 88, "WATERABSORB", "SITRUSBERRY", "CAREFUL", "EARTHQUAKE,POISONJAB,TOXIC,STEALTHROCK", "SPD",
      hard={"ab": "UNAWARE", "item": "LEFTOVERS", "moves": "EARTHQUAKE,GUNKSHOT,CURSE,REST"},
      casual={"moves": "BULLDOZE,POISONJAB,MUDSHOT,AMNESIA"}),
    # Hard only: the cactus at the well. Water Absorb; Sucker Punch behind a Focus Sash.
    P("CACTURNE", 88, "WATERABSORB", "FOCUSSASH", "ADAMANT", "SEEDBOMB,SUCKERPUNCH,DRAINPUNCH,SWORDSDANCE", "A", only="hard"),
    P("PALOSSAND", 89, "WATERCOMPACTION", "SITRUSBERRY", "MODEST", "SCORCHINGSANDS,SHADOWBALL,SHOREUP,GIGADRAIN", "BS",
      hard={"item": "LEFTOVERS"}, casual={"moves": "SCORCHINGSANDS,SHADOWBALL,SANDTOMB,GIGADRAIN"}),
])
rung("LANTERN_ACOLYTE", "Osric", "HOLLOW_CATHEDRAL", "a Gravenmoor lantern-priest (Antumbra). Ghost x1.5 in the nave; Will-O-Wisp never misses",
     "The lantern's still lit. I checked while you were winning.", [
    P("DRIFBLIM", 88, "AFTERMATH", "SITRUSBERRY", "MODEST", "SHADOWBALL,THUNDERBOLT,WILLOWISP,STRENGTHSAP", "HS",
      hard={"ab": "UNBURDEN", "moves": "SHADOWBALL,THUNDERBOLT,CALMMIND,STRENGTHSAP"},
      casual={"moves": "HEX,AIRCUTTER,WILLOWISP,TAILWIND"}),
    P("POLTEAGEIST", 88, "CURSEDBODY", "WHITEHERB", "MODEST", "SHELLSMASH,SHADOWBALL,STOREDPOWER,GIGADRAIN", "S", only="hard"),
    # The graveyard's dog. Last Respects grows when its partner has fallen.
    P("HOUNDSTONE", 89, "SANDRUSH", "SITRUSBERRY", "ADAMANT", "LASTRESPECTS,PLAYROUGH,CRUNCH,BODYPRESS", "HA",
      hard={"ab": "FLUFFY", "item": "LEFTOVERS"}, casual={"moves": "PHANTOMFORCE,PLAYROUGH,CRUNCH,ROAR"}),
])
rung("EMBALMER", "Thessaly", "HOLLOW_CATHEDRAL", "a Vigil embalmer (Antumbra). A Trick Room pair: the perfumer sets it, the mummy walks in it",
     "I've laid out better than me. Gently, now.", [
    P("AROMATISSE", 88, "AROMAVEIL", "SITRUSBERRY", "QUIET", "TRICKROOM,MOONBLAST,PSYCHIC,WISH", "HS", tr=True,
      hard={"item": "MENTALHERB", "moves": "TRICKROOM,MOONBLAST,THUNDERBOLT,WISH"},
      casual={"moves": "MOONBLAST,PSYCHIC,AROMATHERAPY,CHARM"}),
    P("GOURGEIST", 88, "FRISK", "SITRUSBERRY", "BRAVE", "POLTERGEIST,POWERWHIP,WILLOWISP,LEECHSEED", "HA", form=3, tr=True,
      only="hard"),
    P("RUNERIGUS", 89, "WANDERINGSPIRIT", "SITRUSBERRY", "BRAVE", "POLTERGEIST,EARTHQUAKE,BODYPRESS,WILLOWISP", "HA", tr=True,
      hard={"item": "LEFTOVERS"}, casual={"moves": "SHADOWCLAW,BULLDOZE,BRUTALSWING,IRONDEFENSE"}),
])
rung("WARDGUARD", "Aldous", "GRAND_STAGE", "a Wardguard (Crownhaven). The capital's pavilions are a show ground: showpieces draw the applause",
     "Mind the forty-third step on your way up. Tradition.", [
    P("FALINKS", 89, "DEFIANT", "SITRUSBERRY", "JOLLY", "CLOSECOMBAT,MEGAHORN,ROCKSLIDE,THROATCHOP", "A",
      hard={"moves": "CLOSECOMBAT,MEGAHORN,ROCKSLIDE,NORETREAT"},
      casual={"ab": "BATTLEARMOR", "moves": "BRICKBREAK,MEGAHORN,ROCKTOMB,THROATCHOP"}),
    P("ESCAVALIER", 89, "OVERCOAT", "SITRUSBERRY", "ADAMANT", "MEGAHORN,IRONHEAD,DRILLRUN,KNOCKOFF", "HA", only="hard"),
    P("GALLADE", 90, "STEADFAST", "SITRUSBERRY", "JOLLY", "CLOSECOMBAT,PSYCHOCUT,NIGHTSLASH,LEAFBLADE", "A",
      hard={"ab": "JUSTIFIED", "item": "LUMBERRY", "moves": "CLOSECOMBAT,PSYCHOCUT,NIGHTSLASH,SWORDSDANCE"},
      casual={"moves": "BRICKBREAK,PSYCHOCUT,NIGHTSLASH,LEAFBLADE"}),
])
rung("CANTOR", "Anselm", "HOLLOW_CATHEDRAL", "a Choir cantor (Crownhaven), the top rung, in the consecrated nave (stage 2: hymns x1.3). Sound: Hyper Voice and Boomburst",
     "...And rest. Four bars. You've earned them.", [
    P("WIGGLYTUFF", 89, "COMPETITIVE", "SITRUSBERRY", "MODEST", "HYPERVOICE,DAZZLINGGLEAM,FLAMETHROWER,THUNDERWAVE", "HS",
      hard={"item": "THROATSPRAY", "moves": "HYPERVOICE,DAZZLINGGLEAM,FLAMETHROWER,SING"},
      casual={"ab": "CUTECHARM", "moves": "ECHOEDVOICE,DISARMINGVOICE,FLAMETHROWER,CHARM"}),
    P("ALTARIA", 89, "CLOUDNINE", "SITRUSBERRY", "MODEST", "HYPERVOICE,DRAGONPULSE,FLAMETHROWER,ROOST", "BS", only="hard"),
    P("NOIVERN", 90, "INFILTRATOR", "SITRUSBERRY", "TIMID", "BOOMBURST,HURRICANE,DRAGONPULSE,FLAMETHROWER", "S",
      hard={"item": "THROATSPRAY", "moves": "BOOMBURST,HURRICANE,DRACOMETEOR,FLAMETHROWER"},
      casual={"ab": "FRISK", "moves": "HYPERVOICE,AIRSLASH,DRAGONPULSE,SCREECH"}),
])

# --- Ch21: Redeemed Kestrel beside the PC (the tag battle outside the stages, :PRISM_ARENA, cracking) --------------
# The script wrote "version 21", but 20-22 are K2 (rival version = battle * 10 + starter slot), and his starter has to
# follow the player's pick. So a rival who fights as a PARTNER uses the spare versions of a decade:
#   Prismfall::Rival.partner_version(n) = n * 10 + 3 + starter_slot      (Core 006)
# Redeemed Kestrel is partner_version(9): 93 (player chose Grass: his Charizard line), 94 (Fire: Blastoise line),
# 95 (Water: Venusaur line); Core swaps the Gen 1 line to the player's generation as in every rival battle. One
# version each (the same ally in every mode). Three Pokemon at 95-97, the size of Juno's J7. "Morwen" holds the door:
# Wide Guard for the PC, King's Shield for himself. His Scizor is back (Reuben 2026-11-26: Redeemed Kestrel Megas in the
# tag battle): with Morwen's Ring (:ch18_kestrel_ring == :give_now) the Mega plugin's MORWEN_RING swap hands it the
# Scizorite and the ring when the partner registers (pbRegisterPartner fires :on_trainer_load), and the per-trainer
# rule lets both the PC and Kestrel Mega. Without the ring he has no ring of his own (MEGA_EVOLUTION §1.2), as in K8.
for _s in (0, 1, 2):
    S("Ch21 partner - Redeemed Kestrel beside the PC (field :PRISM_ARENA), player starter slot %d. "
      "pbRegisterPartner(:RIVAL_KESTREL, \"Kestrel\", Prismfall::Rival.partner_version(9))." % _s,
      "RIVAL_KESTREL", "Kestrel", 93 + _s, 97, "Not for them. For you. ...Go.", [
        P("SCIZOR", 95, "TECHNICIAN", "LIFEORB", "ADAMANT", "BULLETPUNCH,UTURN,KNOCKOFF,SWORDSDANCE", "HA"),
        starter_mon("RIVAL_KESTREL", _s, 2, 96),
        P("AEGISLASH", 97, "STANCECHANGE", "LEFTOVERS", "QUIET", "KINGSSHIELD,SHADOWBALL,SACREDSWORD,WIDEGUARD", "BS",
          nick="Morwen"),
    ], nobag="partner")

# --- Post-game: the Warden's Gauntlet (story/41_SCRIPT_POSTGAME.md P4): all eighteen, back to back, Lv 100 ------------
# Version 98 for every Warden; Juno is LEADER_JUNO 60 / 61 / 62 (Prismfall::Rival.version_for(6): her starter follows
# the player's). Teams 96-100, ace 100. From Gym 6 on these are the gym six with the Hard sets promoted to Standard
# (as the Festival draws do); Gyms 1-5 are rebuilt with the same partners grown up (Bobbin is a Leavanny now).
# "No fields, no Plates" in Homecoming is a battle rule for the event (setBattleRule("field", :NONE)); the teams are
# the same either way. Refusing Wardens are simply not called.
GAUNTLET_LV = [96, 97, 98, 98, 99, 100]
def gauntlet_from_gym(name):
    """The gym team in its own order (Nyx's Zoroark stays in front of the Honchkrow it copies), Hard sets promoted,
    levels by rank: the gym's ace is the 100."""
    mons = drop_only(promote([w for w in WARDENS if w[2] == name][0][6]))
    rank = sorted(range(len(mons)), key=lambda i: (mons[i]["lv"], i))
    lv = dict(zip(rank, GAUNTLET_LV[-len(rank):]))
    out = []
    for i, m in enumerate(mons):
        m = dict(m, lv=lv[i])
        m["hard"] = {k: v for k, v in m["hard"].items() if k != "lv"}
        m["casual"] = {k: v for k, v in m["casual"].items() if k != "lv"}
        out.append(m)
    return out
def gauntlet(tt, nm, lose, mons, v=98):
    S("Post-game - the Warden's Gauntlet: %s (Lv 100; no field in Homecoming)" % nm, tt, nm, v, 100, lose, mons)
gauntlet("LEADER_DORIAN", "Dorian", "First on the bill, first off it. Darling, what an exit.", [
    P("SMEARGLE", 96, "OWNTEMPO", "FOCUSSASH", "JOLLY", "FAKEOUT,STICKYWEB,ENCORE,PARTINGSHOT", "PD",
      hard={"moves": "SPORE,STICKYWEB,ENCORE,PARTINGSHOT"}, casual={"item": "SITRUSBERRY", "moves": "FAKEOUT,PAYDAY,ENCORE,PARTINGSHOT"}),
    P("CHATOT", 97, "KEENEYE", "THROATSPRAY", "TIMID", "CHATTER,HYPERVOICE,HEATWAVE,ENCORE", "S",
      hard={"moves": "BOOMBURST,CHATTER,HEATWAVE,NASTYPLOT"}),
    P("ZOROARK", 98, "ILLUSION", "LIFEORB", "TIMID", "SHADOWBALL,HYPERVOICE,FLAMETHROWER,UTURN", "S", form=1,
      hard={"moves": "SHADOWBALL,HYPERVOICE,FLAMETHROWER,NASTYPLOT"}),
    P("LOPUNNY", 98, "LIMBER", "SILKSCARF", "JOLLY", "FAKEOUT,RETURN,HIGHJUMPKICK,ICEPUNCH", "A", mega="LOPUNNITE"),
    P("EXPLOUD", 99, "SCRAPPY", "THROATSPRAY", "MODEST", "BOOMBURST,FIREBLAST,FOCUSBLAST,ICEBEAM", "S",
      casual={"moves": "HYPERVOICE,FLAMETHROWER,FOCUSBLAST,ICEBEAM"}),
    P("MELOETTA", 100, "SERENEGRACE", "THROATSPRAY", "MODEST", "RELICSONG,PSYCHIC,CLOSECOMBAT,HYPERVOICE", "S",
      casual={"item": "SITRUSBERRY"}),
])
gauntlet("LEADER_TAMSIN", "Tamsin", "Unpicked again! Oh, I do like how you sew.", [
    P("GALVANTULA", 96, "COMPOUNDEYES", "FOCUSSASH", "TIMID", "STICKYWEB,THUNDER,BUGBUZZ,ENERGYBALL", "S",
      casual={"item": "SITRUSBERRY", "moves": "ELECTROWEB,THUNDERBOLT,BUGBUZZ,ENERGYBALL"}),
    P("MASQUERAIN", 97, "INTIMIDATE", "SITRUSBERRY", "MODEST", "AIRSLASH,BUGBUZZ,HYDROPUMP,TAILWIND", "BS",
      hard={"moves": "QUIVERDANCE,AIRSLASH,BUGBUZZ,HYDROPUMP"}),
    # Every Warden Megas at Lv 100 (MEGA_EVOLUTION.md 6.3): the four whose gyms are below the Mega line get one here.
    # Tamsin's is the Heracross of Briarwick's sap tree (it comes in behind the Sticky Web).
    P("HERACROSS", 98, "GUTS", "SITRUSBERRY", "ADAMANT", "PINMISSILE,ROCKBLAST,CLOSECOMBAT,BULLETSEED", "A", mega="HERACRONITE",
      hard={"moves": "PINMISSILE,ROCKBLAST,CLOSECOMBAT,SWORDSDANCE"}),
    P("CRUSTLE", 98, "STURDY", "SITRUSBERRY", "ADAMANT", "STONEEDGE,XSCISSOR,EARTHQUAKE,STEALTHROCK", "A",
      hard={"item": "WHITEHERB", "moves": "STONEEDGE,XSCISSOR,EARTHQUAKE,SHELLSMASH"}),
    P("RIBOMBEE", 99, "SHIELDDUST", "SITRUSBERRY", "TIMID", "MOONBLAST,BUGBUZZ,PSYCHIC,STUNSPORE", "S",
      hard={"item": "LIFEORB", "moves": "QUIVERDANCE,MOONBLAST,BUGBUZZ,PSYCHIC"}),
    P("LEAVANNY", 100, "OVERCOAT", "LIFEORB", "JOLLY", "LEAFBLADE,XSCISSOR,KNOCKOFF,SHADOWCLAW", "A", nick="Bobbin",
      hard={"moves": "LEAFBLADE,XSCISSOR,KNOCKOFF,SWORDSDANCE"}, casual={"ab": "SWARM"}),
])
_marisol90 = [e for e in EXTRA if e[1] == "LEADER_MARISOL" and e[3] == 90][0][6]
gauntlet("LEADER_MARISOL", "Marisol", "Ha! Tide's out. Buy me a drink and I'll call it a draw.", relevel(_marisol90, GAUNTLET_LV))
gauntlet("LEADER_ROOK", "Rook", "And CUT. No retakes. ...Okay, one retake. Tomorrow.", [
    P("LUXRAY", 96, "INTIMIDATE", "MAGNET", "ADAMANT", "WILDCHARGE,CRUNCH,ICEFANG,VOLTSWITCH", "A",
      hard={"ab": "GUTS", "item": "FLAMEORB", "moves": "FACADE,WILDCHARGE,CRUNCH,PLAYROUGH"}),
    P("MANECTRIC", 97, "LIGHTNINGROD", "MAGNET", "TIMID", "THUNDERBOLT,FLAMETHROWER,VOLTSWITCH,SNARL", "S", mega="MANECTITE",
      hard={"moves": "THUNDERBOLT,OVERHEAT,VOLTSWITCH,SNARL"}),
    P("HELIOLISK", 98, "DRYSKIN", "LIFEORB", "TIMID", "THUNDERBOLT,HYPERVOICE,GRASSKNOT,VOLTSWITCH", "S",
      hard={"moves": "THUNDERBOLT,HYPERVOICE,GRASSKNOT,FOCUSBLAST"}),
    P("ELECTIVIRE", 98, "MOTORDRIVE", "EXPERTBELT", "JOLLY", "WILDCHARGE,ICEPUNCH,CROSSCHOP,EARTHQUAKE", "A"),
    P("TOXTRICITY", 99, "PUNKROCK", "THROATSPRAY", "MODEST", "OVERDRIVE,SLUDGEBOMB,BOOMBURST,VOLTSWITCH", "S",
      casual={"moves": "OVERDRIVE,SLUDGEBOMB,HYPERVOICE,VOLTSWITCH"}),
    P("ROTOM", 100, "LEVITATE", "LEFTOVERS", "TIMID", "HYDROPUMP,THUNDERBOLT,WILLOWISP,VOLTSWITCH", "S", form=2, nick="Camera",
      hard={"moves": "HYDROPUMP,THUNDERBOLT,WILLOWISP,NASTYPLOT"}),
])
gauntlet("LEADER_SAHAR", "Sahar", "The sand keeps this one too. Under a better heading.", [
    P("HIPPOWDON", 96, "SANDSTREAM", "SMOOTHROCK", "IMPISH", "EARTHQUAKE,CRUNCH,SLACKOFF,STEALTHROCK", "PD",
      hard={"moves": "EARTHQUAKE,STONEEDGE,SLACKOFF,YAWN"}, casual={"moves": "HIGHHORSEPOWER,CRUNCH,SLACKOFF,STEALTHROCK"}),
    P("GARCHOMP", 97, "ROUGHSKIN", "SITRUSBERRY", "JOLLY", "EARTHQUAKE,DRAGONCLAW,STONEEDGE,FIREFANG", "A", mega="GARCHOMPITE",
      hard={"moves": "EARTHQUAKE,OUTRAGE,STONEEDGE,SWORDSDANCE"}),
    P("SANDACONDA", 98, "SANDSPIT", "LEFTOVERS", "IMPISH", "HIGHHORSEPOWER,STONEEDGE,GLARE,BRUTALSWING", "BPD",
      hard={"moves": "EARTHQUAKE,STONEEDGE,GLARE,COIL"}),
    P("KROOKODILE", 98, "INTIMIDATE", "SITRUSBERRY", "JOLLY", "CRUNCH,EARTHQUAKE,ROCKSLIDE,FIREFANG", "A",
      hard={"ab": "MOXIE", "item": "LIFEORB", "moves": "KNOCKOFF,EARTHQUAKE,STONEEDGE,CLOSECOMBAT"}),
    # The archaeologist's own find: it and the Terrace Warden came out of the same Gilder mould.
    P("GOLURK", 99, "IRONFIST", "SITRUSBERRY", "ADAMANT", "EARTHQUAKE,SHADOWPUNCH,ICEPUNCH,HAMMERARM", "HA",
      hard={"ab": "NOGUARD", "moves": "DYNAMICPUNCH,EARTHQUAKE,POLTERGEIST,STONEEDGE"}),
    P("CLAYDOL", 100, "LEVITATE", "SOFTSAND", "MODEST", "EARTHPOWER,PSYCHIC,ICEBEAM,RAPIDSPIN", "BS", nick="Effigy",
      hard={"item": "LEFTOVERS", "moves": "SCORCHINGSANDS,PSYCHIC,ICEBEAM,CALMMIND"}),
])
for _nm, _lose in (
        ("Corvin", "Clean. Again. The mire's started keeping a tally in your favour."),
        ("Brann", "HA! Still tempered! Go on, the queue behind me's getting cold."),
        ("Kaito", "...Good. It remembers. So do I. Next."),
        ("Anja", "The ice held for you twice. It doesn't hold for anyone twice."),
        ("Odessa", "Tailwinds, flyer. Eleven down. Don't look at the board."),
        ("Ilsa", "Quiet again. I'm getting used to you. Don't tell anyone."),
        ("Bastian", "Flawless. Twice-cut. I'd set you in a crown, and I've decided not to make any more of those."),
        ("Ysolde", "The candles are still lit. Go on. They'll wait for you."),
        ("Magnus", "Efficient. I redesigned around you. It wasn't enough. Good."),
        ("Nyx", "Lights on, sweetheart. You're still real. Two more."),
        ("Celestine", "And the tale turns its page again. I do like the ones that don't end."),
        ("Sigrun", "All eighteen, in order. That's what we taught you. Go and rest, Champion.")):
    _mons = gauntlet_from_gym(_nm)
    if _nm == "Corvin":
        _i = next(k for k, m in enumerate(_mons) if m["sp"] == "SALAZZLE")
        _mons[_i] = P("BEEDRILL", _mons[_i]["lv"], "SWARM", "BLACKSLUDGE", "JOLLY", "POISONJAB,XSCISSOR,DRILLRUN,UTURN", "A",
                      mega="BEEDRILLITE", hard={"moves": "POISONJAB,UTURN,DRILLRUN,KNOCKOFF"})
    gauntlet("LEADER_" + _nm.upper(), _nm, _lose, _mons)
_j4 = [r for r in RIVALS if r[0] == "RIVAL_JUNO" and r[2] == 4][0][5]
for _s in (0, 1, 2):
    gauntlet("LEADER_JUNO", "Juno", "Ninth on the bill and crying again. Happy crying! Go, go, go.",
             relevel(_j4(_s), GAUNTLET_LV), v=60 + _s)

# ------------------------------------------------------------------------------
# Ch8 Trials (plugins/Prismfall Trials/121_Quests_Cindervault.rb; Trials owner 2026-11-27). Quest versions 50 (+100 Hard,
# +200 Casual). Cindervault, cap 39 (Brann); the Trial of Truth is rank 3 (rec. Lv 41).
# --- Adequate Swords (240): Kessa of EXCELLENT SWORDS, the blade-test on the caldera floor (:VOLCANIC) ---------------
S("Ch8 Trials - Kessa of EXCELLENT SWORDS, AS_ADEQUATE_SWORDS blade-test (240, field :VOLCANIC). The swords are excellent; "
  "No Guard means every edge lands, both ways.", "CRUSHGIRL", "Kessa", 50, 39,
  "...Sharp. Fine. Excellent AND beaten. Both true.", [
    P("HONEDGE", 35, "NOGUARD", "ORANBERRY", "ADAMANT", "SHADOWSNEAK,NIGHTSLASH,RETALIATE,IRONDEFENSE", "A"),
    P("PAWNIARD", 36, "DEFIANT", "BLACKGLASSES", "ADAMANT", "SLASH,ASSURANCE,METALCLAW,TORMENT", "A", only="hard"),
    P("DOUBLADE", 37, "NOGUARD", "EVIOLITE", "ADAMANT", "SHADOWSNEAK,NIGHTSLASH,RETALIATE,IRONDEFENSE", "BA",
      hard={"moves": "SHADOWSNEAK,NIGHTSLASH,IRONHEAD,IRONDEFENSE"}),
])
# --- Seven Bouts (240, the Crucible): seven back to back, no healing, no bag for either side (the rite's rule) -----------
for _note, _tt, _nm, _lose, _mons in (
    ("bout 1 (:VOLCANIC; skipped with the Saltmere barge's paper)", "ASHKAAR_SOLDIER_M", "Orrin", "Waited all morning for that. Worth it. Honestly.", [
        P("HOUNDOOM", 33, "FLASHFIRE", None, "MODEST", "FIREFANG,BITE,TAUNT,SMOG", "S"),
        P("HARIYAMA", 33, "THICKFAT", None, "ADAMANT", "FAKEOUT,VITALTHROW,KNOCKOFF,FORCEPALM", "HA")]),
    ("bout 2 (:VOLCANIC)", "ASHKAAR_SOLDIER_F", "Tavi", "Three years on the Pyre Road. That was the best part. Don't tell anyone.", [
        P("PONYTA", 34, "FLASHFIRE", None, "JOLLY", "FLAMEWHEEL,STOMP,AGILITY,FLAMECHARGE", "A"),
        P("FLETCHINDER", 34, "FLAMEBODY", None, "ADAMANT", "ACROBATICS,FLAMECHARGE,AGILITY,QUICKATTACK", "A")]),
    ("bout 3 (:VOLCANIC)", "ASHKAAR_SOLDIER_M", "Hollen", "The Slag Ward says hello. Loudly.", [
        P("CAMERUPT", 34, "SOLIDROCK", None, "QUIET", "LAVAPLUME,EARTHPOWER,AMNESIA,ROCKSLIDE", "BS"),
        P("MACHOKE", 35, "GUTS", None, "ADAMANT", "VITALTHROW,KNOCKOFF,STRENGTH,LOWSWEEP", "A")]),
    ("bout 4, a DOUBLE (:VOLCANIC)", "ASHKAAR_EMBER_RIDER", "Ilka", "Two at once and still not enough. Fair's fair.", [
        P("GROWLITHE", 35, "INTIMIDATE", None, "ADAMANT", "FIREFANG,CRUNCH,HELPINGHAND,RETALIATE", "A"),
        P("TORKOAL", 35, "WHITESMOKE", None, "BOLD", "LAVAPLUME,BODYSLAM,PROTECT,CLEARSMOG", "BPD"),
        P("SALAZZLE", 35, "CORROSION", None, "TIMID", "INCINERATE,POISONFANG,NASTYPLOT,KNOCKOFF", "S", only="nocasual")]),
    ("bout 5 (:VOLCANIC)", "ASHKAAR_SOLDIER_F", "Senna", "Fifth bout. Nobody's lying to themselves now.", [
        P("GABITE", 36, "ROUGHSKIN", None, "JOLLY", "DRAGONBREATH,SLASH,BULLDOZE,BITE", "A"),
        P("MONFERNO", 36, "IRONFIST", None, "JOLLY", "MACHPUNCH,POWERUPPUNCH,FLAMEWHEEL,CLOSECOMBAT", "A",
          casual={"moves": "MACHPUNCH,POWERUPPUNCH,FLAMEWHEEL,FEINT"})]),
    ("bout 6 (:VOLCANIC)", "ASHKAAR_SOLDIER_M", "Rusk", "...", [
        P("SHELGON", 36, "ROCKHEAD", None, "IMPISH", "DRAGONCLAW,CRUNCH,PROTECT,HEADBUTT", "BPD"),
        P("PIGNITE", 36, "THICKFAT", None, "ADAMANT", "HEATCRASH,ARMTHRUST,ASSURANCE,TAKEDOWN", "A")]),
    ("bout 7, the Legate's adjutant on a Dragon's Den preview (:DRAGONS_DEN)", "ASHKAAR_OFFICER", "Corran",
     "Seven. The Legate will want a word. She'll want it to be short.", [
        P("DRAGONAIR", 37, "MARVELSCALE", None, "ADAMANT", "DRAGONTAIL,AQUATAIL,THUNDERWAVE,AGILITY", "A"),
        P("HAKAMOO", 37, "BULLETPROOF", None, "ADAMANT", "DRAGONCLAW,HEADBUTT,IRONDEFENSE,WORKUP", "BA"),
        P("MAGMAR", 38, "FLAMEBODY", None, "MODEST", "LAVAPLUME,FIREPUNCH,CONFUSERAY,CLEARSMOG", "S")])):
    S("Ch8 Trials - AS_SEVEN_BOUTS, the Crucible (240), " + _note, _tt, _nm, 50, 39, _lose, _mons, nobag=True)
# --- The Trial of Truth (247, the Hall of Oaths): Tribune Halden under oath rules (:VOLCANIC) ---------------------------
S("Ch8 Trials - Tribune Halden, AS_TRIAL_OF_TRUTH (247, field :VOLCANIC): the Legion's word against the PC's. Rank 3.",
  "ASHKAAR_OFFICER", "Halden", 50, 41, "My oath stands down. Not because I lost. Because it wasn't true.", [
    P("KROKOROK", 39, "MOXIE", "SITRUSBERRY", "ADAMANT", "CRUNCH,DIG,TORMENT,SANDTOMB", "A"),
    P("TURTONATOR", 40, "SHELLARMOR", "SITRUSBERRY", "MODEST", "DRAGONPULSE,FLAMETHROWER,BODYSLAM,PROTECT", "BS", only="hard"),
    P("ARCANINE", 40, "INTIMIDATE", "SITRUSBERRY", "ADAMANT", "FLAREBLITZ,EXTREMESPEED,CRUNCH,ROAR", "A"),
    P("DRUDDIGON", 41, "ROUGHSKIN", "SITRUSBERRY", "ADAMANT", "DRAGONCLAW,CRUNCH,HONECLAWS,METALCLAW", "BA"),
])
# --- Afraid of Heights (248, the Dragon Roosts): three spars with Recruit Tamm's Trapinch "Grit" (:DRAGONS_DEN) -------
for _v, _lose, _mon in (
    (50, "That's one. Grit's not even upset.", P("TRAPINCH", 33, "HYPERCUTTER", None, "ADAMANT", "BULLDOZE,CRUNCH,DIG,SANDTOMB", "A", nick="Grit")),
    (51, "Grit jumped! Almost a foot!", P("TRAPINCH", 34, "HYPERCUTTER", None, "ADAMANT", "BULLDOZE,CRUNCH,DIG,BITE", "A", nick="Grit")),
    (52, "...Grit? Grit, you're glowing.", P("VIBRAVA", 36, "LEVITATE", None, "ADAMANT", "DRAGONBREATH,BULLDOZE,SCREECH,BUGBUZZ", "A", nick="Grit"))):
    S("Ch8 Trials - Recruit Tamm, AS_AFRAID_OF_HEIGHTS spar %d (248, field :DRAGONS_DEN; a training spar, no bag)" % (_v - 49),
      "ASHKAAR_SOLDIER_M", "Tamm", _v, 39, _lose, [_mon], nobag=True)

# ------------------------------------------------------------------------------
CAMEO_VERSIONS = (0, 9)   # Rev 4: Festival versions 1-3 retired; sidequest versions come from the new CAMEOS.md

def main():
    OUT.append("# Pokémon Prismfall - trainers (Essentials v21.1 format).\n"
               "# Generated from the Prismfall balance data. See design/BALANCE.md for the scheme:\n"
               "#   [TYPE,Name] = Standard (v), [TYPE,Name,v+100] = Hard, [TYPE,Name,v+200] = Casual.\n"
               "#   Rivals: v = battle*10 + starter_slot (0 Grass, 1 Fire, 2 Water); the Gen 1 starter line is\n"
               "#   swapped at battle start by Prismfall Core. IV/EV order: HP,Atk,Def,Spe,SpA,SpD.\n"
               "# Validate with: python3 -I tools/validate_trainers.py")
    section("WARDENS (Gyms 1-8, 10-18; Gym 9 = Juno J3 below)")
    for gym, tt, nm, cap, field, lose, mons in WARDENS:
        OUT.append("# Gym %d - %s - field :%s - cap %d" % (gym, nm, field, cap))
        OUT.extend(variants(tt, nm, 0, mons, lose, cap))
    section("RIVALS (version = battle*10 + slot; +100 Hard, +200 Casual)")
    for tt, nm, num, cap, lose, build in RIVALS:
        OUT.append("# %s%d" % (nm[0], num) + ("  (Gym 9 Warden battle, field :FLOWER_GARDEN)" if tt == "LEADER_JUNO" else ""))
        for slot in (0, 1, 2):
            mons = build(slot)
            for txt in variants(tt, nm, num * 10 + slot, mons, lose, cap):
                OUT.append(txt)
    section("ROUTE & GYM TRAINERS (stock trainer types; map ids from maps_out/trainers_needed.txt)")
    import importlib.util, os
    _sp = importlib.util.spec_from_file_location("routes", os.path.join(os.path.dirname(os.path.abspath(__file__)), "routes.py"))
    routes = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(routes)
    for row in routes.ROUTES(P):   # (note, type, name, lose, mons, cap[, version]): a version for a returning name
        note, tt, nm, lose, mons, cap = row[:6]
        OUT.append("# " + note)
        OUT.extend(variants(tt, nm, row[6] if len(row) > 6 else 0, mons, lose, cap, route=True))
    section("VILLAIN ADMINS")
    for note, tt, nm, cap, lose, mons in ADMINS:
        OUT.append("# " + note)
        OUT.extend(variants(tt, nm, 0, mons, lose, cap))
    section("STORY ADMINS, THE MOURNER, THE EEVEE OCTAVE, WAR SOLDIERS")
    for note, tt, nm, v, cap, lose, mons, nobag in STORY:
        OUT.append("# " + note)
        if nobag == "partner":   # the player's ally: one version, so Casual and Hard players get the same partner
            OUT.append(render(tt, nm, v, [m for m in mons if m.get("only") != "hard"], lose, 0, cap, nobag=True))
            continue
        OUT.extend(variants(tt, nm, v, mons, lose, cap, nobag=nobag))
    section("FESTIVAL OF CHAMPIONS - final and hijack")
    for tt, nm, cap, lose, mons in BOSSES:
        OUT.extend(variants(tt, nm, 0, mons, lose, cap))
    section("FESTIVAL CHOICE-DRAW TEAMS AND FINALE/RUIN STORY EXTRAS (design/NARRATIVE_KEYS.md 7)")
    for note, tt, nm, v, cap, lose, mons, mega_std in EXTRA:
        OUT.append("# " + note)
        OUT.extend(variants(tt, nm, v, mons, lose, cap, mega_std=mega_std))
    if len(sys.argv) > 1:
        import importlib.util
        spec = importlib.util.spec_from_file_location("cameos", sys.argv[1])
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        section("FESTIVAL OF CHAMPIONS - invited cameo champions (see design/CAMEOS.md)")
        OUT.append("# Optional sidequest cameos (SPINE Rev 4). Version 1 = sidequest fight at its placement level, 2 = post-game\n"
                   "# rematch at 100; each +100 Hard / +200 Casual. Started with Prismfall.cameo_battle(:FESTIVAL_X, \"Name\", v).")
        for cm in mod.CAMEOS(P):
            for v, (ace, mode) in sorted(cm["versions"].items()):
                OUT.append("# %s (%s) v%d - ace %d%s" % (cm["nm"], cm["tt"], v, ace, (" (" + mode + ")") if mode else ""))
                src = cm["v1_mons"] if (v == 1 and cm.get("v1_mons")) else cm["mons"]
                if mode == "last4":
                    src = src[-4:]
                mons = [dict(m, lv=ace + (0 if mode == "flat" else m["lv"])) for m in src]
                OUT.extend(variants(cm["tt"], cm["nm"], v, mons, cm["lose"], ace, mega_std=cm["mega_std"]))
    print("\n".join(OUT))

main()
