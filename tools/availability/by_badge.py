#!/usr/bin/env python3
"""Which Pokemon the player can get with how many badges (Reuben, 2026-12-13: "tell me which pokemon are accessible by
which badge? this will help us balance stuff ... draw upon inspiration from reborn and rejuv").

The layout follows the community availability guides of Reborn and Rejuvenation: one section per badge stretch (the
Pokemon you can have before the next Warden), each line written as its evolution chain with where and how, and the
answers to that Warden marked, as the monotype/availability guides mark them.

Sources (all read only): design/maps.json (map -> badges held), pbs/encounters.txt and pbs/encounters_badgetiers.txt
(wild slots, overlays), the Trials event Pokemon and quests (ruby tools/trials_docs.rb --json), the starters
(plugins/Prismfall Core/001_Config.rb STARTER_LINES, Larch's sanctuary on 101), story gifts (pbAddPokemon in
mapgen/specs), fossils (the Dig Lab on 209), evolution items (item balls, marts, gifts in mapgen/specs, quest
rewards), the base project's species data plus pbs/pokemon_forms_*.txt (Velmoran forms), and the level caps.

Rules: a wild slot counts from max(map segment, method unlock: Good Rod 3, Rock Smash 2, Surf 6, Super Rod 10);
an evolution counts once its level is at or under the cap with that many badges, or once its item can be had;
trade evolutions use the Linking Cord. Wild and gift Pokemon of a Velmoran species are the Velmoran form.

Usage: python3 -I tools/availability/by_badge.py [--base PBS_DIR]   writes design/POKEMON_BY_BADGE.md and
design/pokemon_by_badge.csv.  --check: exit 1 if either file is out of date.
"""
import argparse, csv, importlib.util, io, json, os, re, subprocess, sys
from collections import defaultdict

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
spec = importlib.util.spec_from_file_location("ve", os.path.join(ROOT, "tools", "validate_encounters.py"))
VE = importlib.util.module_from_spec(spec)
spec.loader.exec_module(VE)

POSTGAME = 19
sys.path.insert(0, HERE)
import stages as ST                                   # what a segment means (badges held)
import smogon_strength as SS                          # strength bands (Smogon peak tier since Gen 4)

FLOOR_BADGES = {"S": 16, "A": 12, "B": 8, "C": 4}      # Act V, IV, III, II (Reuben 2026-12-14); D any time. Badges = stages
                                                       # Ironreach (Act II's last stretch) is walked holding 8 already
LINE_JSON = os.path.join(ROOT, "design", "line_floors.json")


def line_floors(sp):
    """{species or species_form: badges}: every member of an evolution line comes no earlier than the act its strongest
    member's band opens in (Reuben 2026-12-14: "make them available after those wardens", "balance strictly from late
    game form strength"). No evolution is held back: the line itself arrives late. The 27 starters' lines are exempt; a
    line whose members are all D has no floor (not listed). Velmoran forms are rated by their stats
    (smogon_strength.velmoran_ratings), and since every one of those species met in Velmora is Velmoran, the plain
    species key (as encounter tables write it) takes its Velmoran line's floor."""
    data = json.load(open(SS.SNAP, encoding="utf-8"))
    forms = SS.form_names()
    velm = SS.velmoran_ratings(data)
    nxt = defaultdict(set)
    for key, d in sp.items():
        form = key.partition("_")[2]
        for tgt, meth, _par in (d["evos"] or sp.get(d.get("base"), {}).get("evos", [])):
            if meth in ("None", "Shedinja"): continue    # Shedinja is Nincada's shed, never a step to Ninjask: its own line
            tkey = f"{tgt}_{form}" if form and f"{tgt}_{form}" in sp else tgt
            if tkey in sp and tkey != key: nxt[key].add(tkey)
    prev = defaultdict(set)
    for k, ts in nxt.items():
        for t in ts: prev[t].add(k)

    def line(key):                                  # the whole connected line (both ways), as a set
        seen, todo = set(), [key]
        while todo:
            k = todo.pop()
            if k in seen: continue
            seen.add(k)
            todo += list(nxt.get(k, ())) + list(prev.get(k, ()))
        return seen

    starter = set()
    for s in starters(): starter |= line(s)
    band = {}
    out, done = {}, set()
    for key in sorted(sp):
        if key in done: continue
        members = line(key)
        done |= members
        if members & starter: continue
        b = 0
        for k in members:
            if k not in band:
                vel = k.partition("_")[2] == "1" and k.partition("_")[0] in VELMORA
                band[k] = velm[k]["band"] if vel and k in velm else "D" if vel else SS.band(SS.peak(SS.sd_id(k, forms), data)[5])
            b = max(b, FLOOR_BADGES.get(band[k], 0))
        if b:
            for k in members: out[k] = b
    for s in VELMORA:                                # wild, gift and egg ones are Velmoran: the plain key is that line's
        if f"{s}_1" in out: out[s] = out[f"{s}_1"]
        else: out.pop(s, None)
    return out


UNLOCK = {"OldRod": 0, "GoodRod": 3, "SuperRod": 10, "RockSmash": ST.stage_for_badges(2), "Water": ST.stage_for_badges(6)}


def unlock_stage(etype):
    """the first stretch an encounter method works in (Rock Smash at 2 badges, Surf at 7; rods where they're given)"""
    for k, b in UNLOCK.items():
        if etype.startswith(k): return b
    return 0
_vf = open(os.path.join(ROOT, "plugins", "Prismfall Core", "048_VelmoraForms.rb"), encoding="utf-8").read()
VELMORA = re.findall(r":([A-Z]+)", _vf[_vf.index("SPECIES = ["):_vf.index("].freeze", _vf.index("SPECIES = ["))])
FOSSILS = {"HELIXFOSSIL": "OMANYTE", "DOMEFOSSIL": "KABUTO", "OLDAMBER": "AERODACTYL", "ROOTFOSSIL": "LILEEP",
           "CLAWFOSSIL": "ANORITH", "SKULLFOSSIL": "CRANIDOS", "ARMORFOSSIL": "SHIELDON", "COVERFOSSIL": "TIRTOUGA",
           "PLUMEFOSSIL": "ARCHEN", "JAWFOSSIL": "TYRUNT", "SAILFOSSIL": "AMAURA"}
METHOD_NAMES = {"Land": "grass", "LandDay": "grass (day)", "LandNight": "grass (night)", "LandMorning": "grass (morning)",
                "LandAfternoon": "grass (afternoon)", "LandEvening": "grass (evening)", "Cave": "cave",
                "CaveDay": "cave (day)", "CaveNight": "cave (night)", "Water": "surfing", "OldRod": "Old Rod",
                "GoodRod": "Good Rod", "SuperRod": "Super Rod", "RockSmash": "Rock Smash",
                "HeadbuttLow": "Headbutt", "HeadbuttHigh": "Headbutt"}

TYPES = ["NORMAL", "FIRE", "WATER", "ELECTRIC", "GRASS", "ICE", "FIGHTING", "POISON", "GROUND", "FLYING", "PSYCHIC",
         "BUG", "ROCK", "GHOST", "DRAGON", "DARK", "STEEL", "FAIRY"]
SE = {"FIRE": "GRASS ICE BUG STEEL", "WATER": "FIRE GROUND ROCK", "ELECTRIC": "WATER FLYING", "GRASS": "WATER GROUND ROCK",
      "ICE": "GRASS GROUND FLYING DRAGON", "FIGHTING": "NORMAL ICE ROCK DARK STEEL", "POISON": "GRASS FAIRY",
      "GROUND": "FIRE ELECTRIC POISON ROCK STEEL", "FLYING": "GRASS FIGHTING BUG", "PSYCHIC": "FIGHTING POISON",
      "BUG": "GRASS PSYCHIC DARK", "ROCK": "FIRE ICE FLYING BUG", "GHOST": "PSYCHIC GHOST", "DRAGON": "DRAGON",
      "DARK": "PSYCHIC GHOST", "STEEL": "ICE ROCK FAIRY", "FAIRY": "FIGHTING DRAGON DARK"}
IMMUNE = {"NORMAL": "GHOST", "FIGHTING": "GHOST", "POISON": "STEEL", "GROUND": "FLYING", "GHOST": "NORMAL",
          "ELECTRIC": "GROUND", "PSYCHIC": "DARK", "DRAGON": "FAIRY"}   # attacking type -> defending type immune to it


def answers(types, wtype):
    """'hits' if a type of this Pokemon is super effective on the Warden's type, 'immune' if it ignores it."""
    t = set(types)
    out = []
    if any(wtype in SE.get(x, "").split() for x in t): out.append("hits")
    if set(IMMUNE.get(wtype, "").split()) & t: out.append("immune")
    return "+".join(out)


def gyms():
    src = open(os.path.join(ROOT, "plugins", "Prismfall Core", "001_Config.rb"), encoding="utf-8").read()
    out = []
    for m in re.finditer(r"\{ index: (\d+), +type: :(\w+), +city: \"([^\"]+)\", +warden: \"([^\"]+)\".*?cap: (\d+)", src):
        out.append({"n": int(m.group(1)), "type": m.group(2), "city": m.group(3), "warden": m.group(4), "cap": int(m.group(5))})
    return out


def starters():
    src = open(os.path.join(ROOT, "plugins", "Prismfall Core", "001_Config.rb"), encoding="utf-8").read()
    blk = src[src.index("STARTER_LINES = {"):]
    blk = blk[:blk.index("\n  }")]
    return re.findall(r"\[:(\w+),", blk)


def load_species(base):
    sp, _prevo = VE.parse_species(base)
    for fn in sorted(os.listdir(os.path.join(ROOT, "pbs"))):
        if not fn.startswith("pokemon_forms_"): continue
        cur = None
        for line in open(os.path.join(ROOT, "pbs", fn), encoding="utf-8"):
            line = line.split("#")[0].strip()
            m = re.match(r"^\[(\w+),(\d+)\]$", line)
            if m:
                b = sp.get(m.group(1), {})
                cur = f"{m.group(1)}_{m.group(2)}"
                sp[cur] = {"types": list(b.get("types", [])), "flags": b.get("flags", ""), "evos": [], "base": m.group(1),
                           "bst": b.get("bst", 0)}
                continue
            if not cur or "=" not in line: continue
            k, v = [x.strip() for x in line.split("=", 1)]
            if k == "Types": sp[cur]["types"] = [t.strip() for t in v.split(",")]
            elif k == "BaseStats": sp[cur]["bst"] = sum(int(x) for x in v.split(","))
            elif k in ("Evolution", "Evolutions"):
                p = [x.strip() for x in v.split(",")]
                for i in range(0, len(p) - 1, 3):
                    sp[cur]["evos"].append((p[i], p[i + 1], p[i + 2] if i + 2 < len(p) else ""))
    names = {}
    for fn in ("pokemon.txt", "pokemon_base_Gen_9_Pack.txt"):
        path = os.path.join(base, fn)
        if not os.path.exists(path): continue
        cur = None
        for line in open(path, encoding="utf-8-sig"):
            m = re.match(r"^\[(\w+)\]", line)
            if m: cur = m.group(1); continue
            m = re.match(r"^Name = (.+)$", line.strip())
            if m and cur and cur not in names: names[cur] = m.group(1)
    return sp, names


def map_info():
    d = json.load(open(os.path.join(ROOT, "design", "maps.json"), encoding="utf-8"))
    items = d if isinstance(d, list) else d.get("maps", d)
    if isinstance(items, dict): items = [dict(v, id=k) for k, v in items.items()]
    out = {}
    for m in items:
        if str(m.get("id", "")).isdigit():
            out[int(m["id"])] = {"name": m.get("name") or f"Map {m['id']}", "seg": m.get("segment"),
                                 "kingdom": m.get("kingdom") or ""}
    return out


def seg_of(mid, maps):
    s = maps.get(mid, {}).get("seg")
    return s if isinstance(s, int) else VE.segment_from_id(mid)


def unlock_badges(cond):
    """the fewest badges a quest/condition string asks for ('badges >= 7' -> 7), else 0"""
    m = re.findall(r"badges\s*>=\s*(\d+)", cond or "")
    return max([int(x) for x in m] or [0])


UNREACHED = set()


def scan_specs(maps):
    """(items: {ITEM: (badges, where)}, gifts: [(species, badges, map, script)])"""
    items, gifts = {}, []

    def give(it, b, where):
        if it not in items or b < items[it][0]: items[it] = (b, where)

    for fn in sorted(os.listdir(os.path.join(ROOT, "mapgen", "specs"))):
        if not fn.endswith(".yaml"): continue
        for doc in yaml.safe_load_all(open(os.path.join(ROOT, "mapgen", "specs", fn), encoding="utf-8")):
            if not isinstance(doc, dict) or "id" not in doc: continue
            mid = int(doc["id"]); b = seg_of(mid, maps); nm = doc.get("name") or maps.get(mid, {}).get("name", "")
            if mid == 990: continue                     # the developer test arena
            if mid in UNREACHED: continue               # nothing leads there (tools/audit/map_faults.py)
            txt = json.dumps(doc, ensure_ascii=False)
            for m in re.finditer(r'"item": "([A-Z0-9_]+)"', txt): give(m.group(1), b, f"item on {nm}")
            for m in re.finditer(r'"items": \[([^\]]*)\]', txt):
                for it in re.findall(r'"([A-Z0-9_]+)"', m.group(1)): give(it, b, f"shop in {nm}")
            for m in re.finditer(r"pbPokemonMart\(\[([^\]]*)\]", txt):
                for it in re.findall(r":([A-Z0-9_]+)", m.group(1)): give(it, b, f"shop in {nm}")
            for m in re.finditer(r"(?:pbReceiveItem|pbItemBall)\(:([A-Z0-9_]+)", txt): give(m.group(1), b, f"given on {nm}")
            for m in re.finditer(r'"script": "((?:[^"\\]|\\.)*)"', txt):
                s = m.group(1)
                if "pbAddPokemon" in s and mid not in (101, 209):
                    gifts.append((re.findall(r":([A-Z][A-Z0-9_]+)", s), b, mid, nm, "gift"))
                if re.search(r"cannotCatch|disablePokeBalls|cannot_catch|Bosses|pf_boss", s): continue   # boss fights: no catching
                gate = POSTGAME if "$game_switches[160]" in s else b      # S160 POSTGAME
                for g in re.findall(r"badge_count >= (\d+)", s):          # a battle behind a badge check
                    gate = max(gate, ST.stage_for_badges(int(g)))
                for w in re.finditer(r"(?:WildBattle\.start|pbWildBattle)\(:([A-Z][A-Z0-9_]+)", s):
                    gifts.append(([w.group(1)], gate, mid, nm, "static"))
    return items, gifts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="/home/claude/ref/ebdx_renovation/PBS")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    sp, names = load_species(a.base)
    LINES = line_floors(sp)
    maps = map_info()
    gl = gyms()
    cap = ST.cap_for
    nextg = lambda b: gl[ST.next_gym(b) - 1] if ST.next_gym(b) <= 18 else None

    def disp(key):
        base, _, form = key.partition("_")
        if key not in sp and base in sp: key = base
        nm = names.get(sp.get(key, {}).get("base", base), base.title())
        if form:
            tag = "Velmoran" if base in VELMORA and form == "1" else f"form {form}"
            return f"{nm} ({tag})"
        return nm

    best = {}   # key -> (badges, how, where, note)

    def offer(key, b, how, where, note=""):
        if key not in sp: return
        if key not in best or b < best[key][0] or (b == best[key][0] and how == "wild" and best[key][1] != "wild"):
            best[key] = (b, how, where, note)

    def player_form(s):
        return f"{s}_1" if s in VELMORA and f"{s}_1" in sp else s

    # what tools/audit/map_faults.py found the player can't use: maps nothing leads to, wild tables nothing triggers
    # (re-run it with --all --md docs/MAP_FAULTS.md after map work; it rewrites design/map_faults.json)
    mf_path = os.path.join(ROOT, "design", "map_faults.json")
    mf = json.load(open(mf_path, encoding="utf-8")) if os.path.exists(mf_path) else {}
    unreached = set(mf.get("unreached", []))
    UNREACHED.update(unreached)
    dead_tables = {int(k): set(v) for k, v in (mf.get("dead_tables") or {}).items()}
    # 1. wild slots
    errs = []
    enc = VE.parse_encounters(os.path.join(ROOT, "pbs", "encounters.txt"), VE.parse_enc_types(""), errs)
    tiers = VE.parse_encounters(os.path.join(ROOT, "pbs", "encounters_badgetiers.txt"), VE.parse_enc_types(""), errs)
    unused_versions = set()
    for (mid, ver), d in list(enc.items()) + list(tiers.items()):
        tier_b = 0
        if ver >= 100:
            tier_b, ver = ver % 100, ver // 100 - 1
        if ver == 1 or ver == 2:
            unused_versions.add((mid, ver)); continue        # nothing switches encounter_version 1/2 on yet
        vmin = POSTGAME if ver == 3 else 0
        mb = seg_of(mid, maps)
        if mid in unreached: continue
        for et, slots in d["types"].items():
            if et in dead_tables.get(mid, ()) or (et.startswith("Land") and "Land" in dead_tables.get(mid, ())): continue
            tot = sum(s[0] for s in slots) or 1
            if tier_b:   # an overlay adds its weights to the map's own table (weights out of its ~100)
                tot += sum(s[0] for s in enc.get((mid, ver), {}).get("types", {}).get(et, []))
            for w, s, lo, hi, _ in slots:
                b = max(mb, unlock_stage(et), vmin, ST.stage_for_badges(tier_b) if tier_b else 0)
                key = player_form(s) if "_" not in s else s
                where = f"{maps.get(mid, {}).get('name', d['name'] or mid)} ({METHOD_NAMES.get(et, et)}, {round(100 * w / tot)}%, Lv {lo}" + \
                        (f"-{hi}" if hi != lo else "") + (f", after Badge {tier_b}" if tier_b else "") + ")"
                offer(key, b, "wild", where)
    # 2. starters (Larch's sanctuary, map 101)
    for s in starters():
        offer(s, 0, "starter", "Larch's Wayfarer Sanctuary (one of 27, Lv 5)")
    # 3. Trials event Pokemon and quest items
    tj = json.loads(subprocess.run(["ruby", os.path.join(ROOT, "tools", "trials_docs.rb"), "--json"], capture_output=True,
                                   text=True, check=True).stdout)
    quests = {q["id"]: q for q in tj["quests"]}
    for mon in tj["mons"]:
        if mon.get("stub"): continue
        if mon.get("catchable") is False: continue     # a spar: it can't be kept (EL_SCARECROW_SPAR, EL_KECLEON)
        if mon.get("map") in unreached: continue
        q = quests.get(mon.get("quest") or "", {})
        ch = mon.get("chapter") or 0
        floor = POSTGAME if ch >= 22 else min(18, max(0, ch - 2))     # chapter = badges + 2 from Ch3; 22 = post-game
        b = max(ST.stage_for_badges(mon["badges"] or 0), ST.stage_for_badges(unlock_badges(q.get("unlock"))),
                seg_of(mon["map"], maps) if mon.get("map") else 0, floor)
        s = mon["species"] + (f"_{mon['form']}" if mon.get("form") else "")
        if not mon.get("form"): s = player_form(mon["species"])
        lvl = f", Lv {mon['level']}" if mon.get("level") else ""
        offer(s, b, "event", f"{mon.get('where') or maps.get(mon.get('map'), {}).get('name', '')} ({mon['kind']}{lvl}; quest {mon.get('quest')})")
    items, gifts = scan_specs(maps)
    # Bob's bait shack on Lantern Isle (658) opens after his fight (plugins/Prismfall Trials/019_Trials_Bob.rb)
    bob = open(os.path.join(ROOT, "plugins", "Prismfall Trials", "019_Trials_Bob.rb"), encoding="utf-8").read()
    for it in re.findall(r":([A-Z0-9_]+)", bob[bob.index("STOCK = ["):bob.index("].freeze", bob.index("STOCK = ["))]):
        b = seg_of(658, maps)
        if it not in items or b < items[it][0]: items[it] = (b, "Bob's shack, Lantern Isle")
    for q in tj["quests"]:
        if q.get("stub"): continue
        b = max(ST.stage_for_badges(unlock_badges(q.get("unlock"))), seg_of(q["map"], maps) if q.get("map") else 0)
        for it in q.get("items") or []:
            if it not in items or b < items[it][0]: items[it] = (b, f"reward of {q['title']}")
    # 4. story gifts (pbAddPokemon in map scripts) and fossils (Dig Lab, 209)
    for syms, b, mid, nm, kind in gifts:
        for s in syms:
            if s in sp and s not in FOSSILS:
                offer(player_form(s), b, kind, f"{nm} ({'story gift' if kind == 'gift' else 'one-off wild battle'})")
    # the Dig Lab revives each fossil from its line's floor (story_zzz_strength_floors.py writes `wait = { :ITEM => n }`)
    lab = json.dumps([d for f in os.listdir(os.path.join(ROOT, "mapgen", "specs")) if f.startswith("209_")
                      for d in yaml.safe_load_all(open(os.path.join(ROOT, "mapgen", "specs", f), encoding="utf-8")) if d])
    lab = lab.encode().decode("unicode_escape")                 # the script text, unwrapped
    mw = re.search(r"wait = \{([^}]*)\}", lab)
    FOSSIL_BADGES = {k: int(v) for k, v in re.findall(r":(\w+) => (\d+)", mw.group(1))} if mw else {"OLDAMBER": 12}
    for fos, s in FOSSILS.items():
        if fos in items:
            offer(s, max(seg_of(209, maps), items[fos][0], ST.stage_for_badges(FOSSIL_BADGES.get(fos, 0))), "fossil", f"Dig Lab, Duneholt ({fos.title()}: {items[fos][1]})")
    # 5. evolutions, to a fixed point
    linking = items.get("LINKINGCORD", (None, ""))[0]
    changed = True
    while changed:
        changed = False
        for key in list(best):
            b0 = best[key][0]
            d = sp[key]
            evos = d["evos"] or sp.get(d["base"], {}).get("evos", [])
            form = key.partition("_")[2]
            for tgt, meth, par in evos:
                if meth == "None": continue               # the base PBS's placeholder: only another form evolves that way
                tkey = f"{tgt}_{form}" if form and f"{tgt}_{form}" in sp else tgt
                if tkey not in sp: continue
                need, note = b0, ""
                if (meth.startswith("Level") or meth in VE.LEVEL_METHODS) and par.isdigit():
                    lv = int(par)
                    need = next((b for b in range(b0, 20) if cap(b) >= lv), None)
                    note = f"Lv {lv}"
                elif meth.startswith("Item") or meth.startswith("HoldItem") or meth.endswith("HoldItem"):
                    it = items.get(par)
                    need = max(b0, it[0]) if it else None
                    note = f"{par.title()}" + ("" if it else " (not placed in the game)")
                elif meth.startswith("Trade"):
                    req = [linking] + ([items.get(par, (None,))[0]] if meth == "TradeItem" else [])
                    need = None if None in req else max([b0] + req)
                    note = "Linking Cord" + (f" + {par.title()}" if meth == "TradeItem" else "")
                else:
                    note = meth + (f" {par}" if par else "")
                if need is None: continue
                cur = best.get(tkey)
                if cur is None or need < cur[0]:
                    best[tkey] = (need, "evolution", f"from {disp(key)}", note); changed = True

    # ---- write --------------------------------------------------------------
    rows = []
    for key, (b, how, where, note) in best.items():
        d = sp[key]
        if any(f in d.get("flags", "") for f in VE.SPECIAL_FLAGS): legend = True
        else: legend = False
        nxt = nextg(b)
        rows.append({"pokemon": disp(key), "id": key, "types": "/".join(t.title() for t in d["types"]), "bst": d["bst"],
                     "stage": b, "act": ST.ACTS[ST.act_of(b)], "badges": ST.badges_held(b),
                     "before": (f"Gym {nxt['n']} {nxt['warden']}" if nxt else ("Festival" if b == 18 else "post-game")),
                     "how": how, "where": where, "evolves_by": note,
                     "next_warden": f"{nxt['warden']} ({nxt['type'].title()})" if nxt else "",
                     "answers_next": answers(d["types"], nxt["type"]) if nxt else "", "legendary": "yes" if legend else ""})
    rows.sort(key=lambda r: (r["stage"], r["how"] == "evolution", r["pokemon"]))
    cols = ["pokemon", "id", "types", "bst", "stage", "act", "badges", "before", "how", "where", "evolves_by", "next_warden",
            "answers_next", "legendary"]
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n")
    w.writeheader(); w.writerows(rows)
    csv_text = buf.getvalue()

    md = ["# POKEMON_BY_BADGE — which Pokémon you can have at each stretch of the story", "",
          "> **Generated** by `python3 -I tools/availability/by_badge.py` (don't edit by hand). Layout after the Reborn and",
          "> Rejuvenation community availability guides: one section per badge stretch, each Pokémon with the earliest way to",
          "> get it, and the answers to the next Warden marked. Sortable copy: `design/pokemon_by_badge.csv`.",
          "> **Stages** are maps.json's segments: the badges held there, so stage n leads to Gym n + 1 (Saltmere, stage 0, to",
          "> Dorian's Gym 1; Ironreach, stage 7, to Kaito's Gym 8), with that gym's cap (`tools/availability/stages.py`).",
          "> **Counts:** a wild slot from max(map stage, its method: Rock Smash with 2 badges, Surf with 6, the Good Rod from stage 3, the Super Rod from 10);",
          "> an evolution once its level is under that stretch's cap or its item/Linking Cord can be had; wild and gift",
          "> Pokémon of a Velmoran species are the Velmoran form. **Answers:** `hits` = one of its types is super effective on",
          "> the next Warden's type, `immune` = it ignores that type (typing only, not moves). Legendaries are listed only where",
          "> the game hands one out.", ""]
    md += ["## Summary", "", "| Stage | Act | Badges held | Next Warden | Cap | New Pokémon | Of them evolutions | Total | Answers in total |",
           "|---|---|---|---|---|---|---|---|---|"]
    total = 0
    by_b = defaultdict(list)
    for r in rows: by_b[r["stage"]].append(r)
    for b in range(0, POSTGAME + 1):
        rs = by_b.get(b, [])
        total += len(rs)
        nxt = nextg(b)
        if nxt:
            ans = sum(1 for r in rows if r["stage"] <= b and answers([t.upper() for t in r["types"].split("/")], nxt["type"]))
        else:
            ans = ""
        label = f"Gym {nxt['n']} {nxt['warden']} ({nxt['type'].title()}, {nxt['city']})" if nxt else ("Festival of Champions" if b == 18 else "post-game")
        md.append(f"| {b} | {ST.ACTS[ST.act_of(b)]} | {ST.badges_held(b)} | {label} | {cap(b)} | {len(rs)} | "
                  f"{sum(1 for r in rs if r['how'] == 'evolution')} | {total} | {ans} |")
    md.append("")
    for b in range(0, POSTGAME + 1):
        rs = by_b.get(b, [])
        if not rs: continue
        nxt = nextg(b)
        head = (f"## Stage {b} ({ST.ACTS[ST.act_of(b)]}, {ST.badges_held(b)} badge{'s' if ST.badges_held(b) != 1 else ''}) — "
                f"before Gym {nxt['n']}: {nxt['warden']} ({nxt['type'].title()}), cap {cap(b)}"
                if nxt else ("## Stage 18 (Act V, 18 badges) — the Festival of Champions" if b == 18 else "## Post-game"))
        md += [head, "", "| Pokémon | Types | BST | How | Where / from | Evolves by | Answers |", "|---|---|---|---|---|---|---|"]
        for r in rs:
            md.append(f"| {r['pokemon']} | {r['types']} | {r['bst']} | {r['how']} | {r['where']} | {r['evolves_by']} | {r['answers_next']} |")
        md.append("")
    if unused_versions:
        md += ["## Not counted", "",
               "Encounter versions 1 (Bleed-spread, Act IV+) and 2 (Ruin Route) are written for these maps, but nothing in the game"
               " switches `encounter_version` on yet: " + ", ".join(f"{maps.get(m, {}).get('name', m)} (v{v})" for m, v in sorted(unused_versions)) + ".", ""]
    md_text = "\n".join(md)

    out_md = os.path.join(ROOT, "design", "POKEMON_BY_BADGE.md")
    out_csv = os.path.join(ROOT, "design", "pokemon_by_badge.csv")
    outs = ((out_md, md_text), (out_csv, csv_text), (LINE_JSON, json.dumps(LINES, indent=0, sort_keys=True) + "\n"))
    if a.check:
        stale = [p for p, t in outs if not os.path.exists(p) or open(p, encoding="utf-8").read() != t]
        print("by_badge: " + ("out of date: " + ", ".join(os.path.basename(p) for p in stale) if stale else "current"))
        return 1 if stale else 0
    for p, t in outs:
        open(p, "w", encoding="utf-8").write(t)
    print(f"by_badge: {len(rows)} Pokémon (species and forms); {sum(1 for r in rows if r['stage'] == 0)} before Badge 1; "
          f"wrote design/POKEMON_BY_BADGE.md, design/pokemon_by_badge.csv and the line floors ({len(LINES)} species)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
