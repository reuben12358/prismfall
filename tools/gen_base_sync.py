#!/usr/bin/env python3
"""Writes plugins/~Prismfall Base Fixes/007_BaseDataSync.rb: the battle data on which the two base projects of
docs/SETUP.md disagree, as the PLAYABLE one (option A, Gen 9 Pack 3.3.8) has it, plus the legacy TM rule.

    python3 -I tools/gen_base_sync.py            # rewrite the file
    python3 -I tools/gen_base_sync.py --check    # exit 1 if the file is not what the two references give
    python3 -I tools/gen_base_sync.py --report   # print what differs, write nothing

  --a DIR   PBS of option A, the reference (default /home/claude/ref/ebdx_renovation/PBS)
  --b DIR   PBS of option B (default /home/claude/ref/ebdx/PBS)

What goes in: for every move both bases define, each of Type / Category / Power / Accuracy / TotalPP / Target /
Priority / FunctionCode / Flags / EffectChance that differs; for every species and form both define, each of
Types / BaseStats / Abilities / HiddenAbilities that differs (forms resolved against their base species, as the
compiler does). What stays out: names and texts, learnsets, evolutions, items, and everything only one base has
(option A's Legends Z-A Megas, Shadow moves and type): none of that is used by Prismfall's own data.

LEGACY_TUTOR_MOVES: moves whose TM Prismfall hands the player and whose compatibility the Gen 9 learnsets of
option A cut. Each listed species could learn the move through Gen 8 (it is in option B's lists) and gets it back
as a TM/tutor move. tools/validate_trainers.py reads the same table.
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "plugins", "~Prismfall Base Fixes", "007_BaseDataSync.rb")
DEF_A = "/home/claude/ref/ebdx_renovation/PBS"
DEF_B = "/home/claude/ref/ebdx/PBS"

# TM49 Scald is a pickup in Ebb Hollow (map 588, Chapter 5; mapgen/specs/588_ebb_hollow.yaml) and three fields are built around it
# (Ashen Waste, Volcanic, Glass Dunes).
LEGACY_MOVES = ["SCALD"]

MOVE_FIELDS = [("Type", "type", "sym"), ("Category", "category", "cat"), ("Power", "power", "int"),
               ("Accuracy", "accuracy", "int"), ("TotalPP", "total_pp", "int"), ("Target", "target", "sym"),
               ("Priority", "priority", "int"), ("FunctionCode", "function_code", "str"),
               ("Flags", "flags", "strs"), ("EffectChance", "effect_chance", "int")]
MOVE_DEFAULTS = {"Power": "0", "Accuracy": "100", "TotalPP": "5", "Target": "None", "Priority": "0",
                 "FunctionCode": "None", "Flags": "", "EffectChance": "0", "Category": "Status", "Type": "NONE"}
CATEGORY = {"Physical": 0, "Special": 1, "Status": 2}
SPECIES_FIELDS = [("Types", "types", "syms"), ("BaseStats", "base_stats", "ints"),
                  ("Abilities", "abilities", "syms"), ("HiddenAbilities", "hidden_abilities", "syms")]


def sections(pbs, names):
    out = {}
    for n in names:
        path = os.path.join(pbs, n)
        if not os.path.exists(path):
            continue
        cur = None
        with open(path, encoding="utf-8-sig", errors="replace") as fh:
            for line in fh:
                line = line.rstrip("\r\n")
                m = re.match(r"^\[\s*(.+?)\s*\]\s*$", line)
                if m:
                    cur = re.sub(r"\s*,\s*", ",", m.group(1))
                    out[cur] = {}
                    continue
                if cur is None or line.lstrip().startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                out[cur][k.strip()] = v.strip()
    return out


def csv(v):
    return [x.strip() for x in (v or "").split(",") if x.strip()]


class Base:
    def __init__(self, pbs):
        self.pbs = pbs
        self.moves = sections(pbs, ["moves.txt", "moves_Gen_9_Pack.txt", "moves_shadow_pkmn.txt"])
        self.species = sections(pbs, ["pokemon.txt", "pokemon_base_Gen_9_Pack.txt"])
        self.forms = sections(pbs, ["pokemon_forms.txt", "pokemon_forms_Gen_9_Pack.txt"])
        if not self.moves or not self.species:
            sys.exit("gen_base_sync: no moves.txt / pokemon.txt in %s" % pbs)

    def entries(self):
        """id -> resolved section ("PELIPPER" or "SLOWKING_1"); a form inherits what it does not state."""
        out = dict(self.species)
        for key, sec in self.forms.items():
            sp, form = key.split(",")
            base = self.species.get(sp)
            if base is None:
                continue
            merged = dict(base)
            merged.update(sec)
            out["%s_%s" % (sp, form)] = merged
        return out

    @staticmethod
    def learns(sec, move):
        lv = csv(sec.get("Moves"))
        return move in lv[1::2] or move in csv(sec.get("TutorMoves")) or move in csv(sec.get("EggMoves"))


def diff(a, b):
    moves = {}
    for mid in sorted(set(a.moves) & set(b.moves)):
        for key, attr, kind in MOVE_FIELDS:
            va = a.moves[mid].get(key, MOVE_DEFAULTS[key])
            vb = b.moves[mid].get(key, MOVE_DEFAULTS[key])
            same = (sorted(csv(va)) == sorted(csv(vb))) if kind == "strs" else (va == vb)
            if not same:
                moves.setdefault(mid, []).append((key, attr, kind, va, vb))
    ea, eb = a.entries(), b.entries()
    species = {}
    for sid in sorted(set(ea) & set(eb)):
        for key, attr, kind in SPECIES_FIELDS:
            va, vb = csv(ea[sid].get(key)), csv(eb[sid].get(key))
            if va != vb:
                species.setdefault(sid, []).append((key, attr, kind, va, vb))
    legacy = {}
    for mv in LEGACY_MOVES:
        lst = []
        for sid in sorted(set(ea) & set(eb)):
            if "MegaStone" in ea[sid] or "MegaMove" in ea[sid]:
                continue
            if Base.learns(eb[sid], mv) and not Base.learns(ea[sid], mv):
                lst.append(sid)
        legacy[mv] = lst
    return moves, species, legacy


def rb(kind, v):
    if kind == "int":
        return str(int(v))
    if kind == "sym":
        return ":" + v
    if kind == "cat":
        return str(CATEGORY[v])
    if kind == "str":
        return '"%s"' % v
    if kind == "strs":
        return "[" + ", ".join('"%s"' % x for x in csv(v)) + "]"
    if kind == "syms":
        return "[" + ", ".join(":" + x for x in v) + "]"
    if kind == "ints":
        return "[" + ", ".join(str(int(x)) for x in v) + "]"
    raise ValueError(kind)


def wrap_syms(ids, indent, width=118):
    lines, cur = [], indent
    for i, s in enumerate(ids):
        tok = ":" + s + ("," if i < len(ids) - 1 else "")
        if len(cur) + len(tok) + 1 > width and cur.strip():
            lines.append(cur.rstrip())
            cur = indent
        cur += tok + " "
    if cur.strip():
        lines.append(cur.rstrip())
    return "\n".join(lines)


HEADER = '''#===============================================================================
# Prismfall Base Fixes - one set of battle data on both base projects
#===============================================================================
# GENERATED by tools/gen_base_sync.py from the PBS of the two base projects in docs/SETUP.md. Do not edit by hand:
# change the generator (or the base) and run it again; `--check` says whether this file is current.
#
# The two base projects ship different Generation 9 Pack versions (option A 3.3.8, option B 3.2.5) and their move
# and species data differ: on option B seventeen older slicing moves carry no Slicing flag, the wind and punching
# flags are missing, Gallade has no Sharpness, Mega Scizor's stats are in the wrong order, and so on. Option A is
# the one the game is played and tested on, so this file carries option A's value for every battle field the two
# disagree on and writes it into the loaded data. On option A it changes nothing; on option B it makes every
# battle run on the same numbers. tools/harness/run_base_sync.rb checks both.
#
# LEGACY_TUTOR_MOVES is Prismfall's own rule, applied on both bases: TM49 Scald is a pickup in Ebb Hollow (Chapter 5)
# and three fields are built around it, but option A's Gen 9 learnsets removed it from most of the species that
# learned it through Gen 8. Those species get it back as a TM move. tools/validate_trainers.py reads this table.
#===============================================================================
module PrismfallBaseSync
'''

FOOTER = '''
  STAT_ORDER = [:HP, :ATTACK, :DEFENSE, :SPEED, :SPECIAL_ATTACK, :SPECIAL_DEFENSE].freeze   # PBS order

  @applied = { :moves => 0, :species => 0, :tutor => 0 }
  def self.applied; @applied; end

  def self.set(obj, ivar, want)
    return false if obj.instance_variable_get(ivar) == want
    obj.instance_variable_set(ivar, want.is_a?(Array) || want.is_a?(Hash) ? want.dup : want)
    return true
  end

  def self.apply_moves
    return if !defined?(GameData::Move)
    MOVES.each do |id, want|
      mv = GameData::Move::DATA[id]
      next if !mv
      want.each { |attr, val| @applied[:moves] += 1 if set(mv, "@#{attr}", val) }
    end
  end

  def self.apply_species
    return if !defined?(GameData::Species)
    SPECIES.each do |id, want|
      sp = GameData::Species::DATA[id]
      next if !sp
      want.each do |attr, val|
        if attr == :base_stats
          val = STAT_ORDER.each_with_index.map { |s, i| [s, val[i]] }.to_h
        elsif attr == :abilities || attr == :hidden_abilities
          next if !GameData::Ability::DATA.empty? && val.any? { |a| !GameData::Ability::DATA.key?(a) }
        end
        @applied[:species] += 1 if set(sp, "@#{attr}", val)
      end
    end
    LEGACY_TUTOR_MOVES.each do |move, ids|
      next if !GameData::Move::DATA.empty? && !GameData::Move::DATA.key?(move)
      ids.each do |id|
        sp = GameData::Species::DATA[id]
        next if !sp || !sp.tutor_moves || sp.tutor_moves.include?(move)
        next if sp.moves.any? { |m| m[1] == move } || (sp.egg_moves && sp.egg_moves.include?(move))
        sp.tutor_moves.push(move)
        @applied[:tutor] += 1
      end
    end
  end
end

# The data is written as each class loads its .dat file, so it also holds after a recompile in Debug mode.
if defined?(GameData::Move) && defined?(GameData::Species)
  class << GameData::Move
    alias prismfall_base_sync_load load unless method_defined?(:prismfall_base_sync_load)
    def load
      prismfall_base_sync_load
      PrismfallBaseSync.apply_moves
    end
  end

  class << GameData::Species
    alias prismfall_base_sync_load load unless method_defined?(:prismfall_base_sync_load)
    def load
      prismfall_base_sync_load
      PrismfallBaseSync.apply_moves      # the legacy TM rule looks the move up
      PrismfallBaseSync.apply_species
    end
  end
end
'''


def render(moves, species, legacy):
    out = [HEADER.rstrip("\n")]
    out.append("  # %d moves. Option B's value is in the comment." % len(moves))
    out.append("  MOVES = {")
    rows = []
    for mid, ds in moves.items():
        body = ", ".join(":%s => %s" % (attr, rb(kind, va)) for _, attr, kind, va, _ in ds)
        was = []
        for key, _, kind, va, vb in ds:
            if kind == "strs":
                lacks = [f for f in csv(va) if f not in csv(vb)]
                extra = [f for f in csv(vb) if f not in csv(va)]
                was.append(" and ".join(([("no " + "/".join(lacks))] if lacks else []) + ([("also " + "/".join(extra))] if extra else [])))
            else:
                was.append("%s %s" % (key, vb if vb != "" else "none"))
        rows.append("    :%s => { %s }," % (mid, body) + "   # B: " + "; ".join(was))
    if rows:
        rows[-1] = rows[-1].replace("},   # B:", "}    # B:", 1)
    out += rows
    out.append("  }.freeze")
    out.append("")
    out.append("  # %d species and forms (id as in GameData::Species: SPECIES or SPECIES_form). Stats in PBS order." % len(species))
    out.append("  SPECIES = {")
    rows = []
    for sid, ds in species.items():
        body = ", ".join(":%s => %s" % (attr, rb(kind, va)) for _, attr, kind, va, _ in ds)
        was = "; ".join("%s %s" % (key, ",".join(vb) if vb else "none") for key, _, _, _, vb in ds)
        rows.append("    :%s => { %s }," % (sid, body) + "   # B: " + was)
    if rows:
        rows[-1] = rows[-1].replace("},   # B:", "}    # B:", 1)
    out += rows
    out.append("  }.freeze")
    out.append("")
    out.append("  LEGACY_TUTOR_MOVES = {")
    items = list(legacy.items())
    for i, (mv, ids) in enumerate(items):
        out.append("    :%s => [   # %d species and forms" % (mv, len(ids)))
        out.append(wrap_syms(ids, "      "))
        out.append("    ]" + ("," if i < len(items) - 1 else ""))
    out.append("  }.freeze")
    out.append(FOOTER.rstrip("\n"))
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--a", default=DEF_A)
    ap.add_argument("--b", default=DEF_B)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--report", action="store_true")
    args = ap.parse_args()
    a, b = Base(args.a), Base(args.b)
    moves, species, legacy = diff(a, b)
    text = render(moves, species, legacy)
    if args.report:
        by = {}
        for ds in moves.values():
            for key, *_ in ds:
                by[key] = by.get(key, 0) + 1
        print("moves that differ: %d (%s)" % (len(moves), ", ".join("%s %d" % kv for kv in sorted(by.items(), key=lambda kv: -kv[1]))))
        for sid, ds in species.items():
            print("  %s: %s" % (sid, "; ".join("%s %s -> %s" % (key, ",".join(vb) or "none", ",".join(va)) for key, _, _, va, vb in ds)))
        for mv, ids in legacy.items():
            print("legacy %s: %d species and forms" % (mv, len(ids)))
        return 0
    if args.check:
        cur = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
        if cur != text:
            print("gen_base_sync: %s is not current; run tools/gen_base_sync.py" % os.path.relpath(OUT, ROOT))
            return 1
        print("gen_base_sync: current (%d moves, %d species and forms, %s)" %
              (len(moves), len(species), ", ".join("%s on %d" % (m, len(i)) for m, i in legacy.items())))
        return 0
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %s: %d moves, %d species and forms, %s" %
          (os.path.relpath(OUT, ROOT), len(moves), len(species), ", ".join("%s on %d" % (m, len(i)) for m, i in legacy.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
