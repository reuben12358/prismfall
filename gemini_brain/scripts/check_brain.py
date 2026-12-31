#!/usr/bin/env python3
"""Zero-dependency validator & sync tool for Pokémon Prismfall's durable brain.

Validates:
  1. index.jsonl schema, unique IDs, resolved file paths, and edge references.
  2. Zero retired pre-reboot character/faction leaks in active brain files
     (outside explicit ban/compliance lines and references/archive_pre_reboot.md).
  3. CURRENT_HANDOFF.md exists, <= 80 lines, and has all required sections.
  4. Root GEMINI.md exists and contains the verbatim Work Efficiently rule.
  5. Zero forbidden never-stage files staged in repo or /home/antigravity/pf_wt.
  6. Exact byte-for-byte sync between ~/.gemini/skills/prismfall-brain/ and
     reuben12358/prismfall/gemini_brain/ (SKILL.md, index.jsonl, references/,
     playbooks/, scripts/).

Usage:
  python3 gemini_brain/scripts/check_brain.py --check
  python3 gemini_brain/scripts/check_brain.py --push-to-repo
  python3 gemini_brain/scripts/check_brain.py --pull-to-skill
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path("/home/antigravity/.gemini/skills/prismfall-brain")
REPO_DIR = Path("/home/antigravity/reuben12358/prismfall")
BRAIN_DIR = REPO_DIR / "gemini_brain"
INDEX_FILE = BRAIN_DIR / "index.jsonl"
HANDOFF_FILE = BRAIN_DIR / "CURRENT_HANDOFF.md"
ROOT_GEMINI_MD = REPO_DIR / "GEMINI.md"
MAX_HANDOFF_LINES = 80

REQUIRED_HANDOFF_SECTIONS = (
    "## Verified Repo State",
    "## Active Milestone",
    "## Exact Technical State",
    "## Next Milestone",
)

FORBIDDEN_STAGE_SUFFIXES = (
    "maps_out/Data/MapInfos.rxdata",
    "mapgen/ruby/021_QuietWard.rb",
    "prismfall_velmora.png",
)

SYNC_ENTRIES = ("SKILL.md", "index.jsonl", "references", "playbooks", "scripts")
VALID_STATUSES = {"ACTIVE-REV2.1", "LOCKED", "BANNED"}
REQUIRED_INDEX_KEYS = {"id", "kind", "status", "path", "summary"}
EDGE_KEYS = ("requires", "conflicts_with")

# Retired pre-reboot character/faction patterns forbidden in active brain files
# (except on explicit ban-list lines or inside references/archive_pre_reboot.md).
PRE_REBOOT_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("Kestrel", re.compile(r"\bKestrel\b", re.IGNORECASE)),
    ("Valen", re.compile(r"\bValen\b", re.IGNORECASE)),
    ("Morwen", re.compile(r"\bMorwen\b", re.IGNORECASE)),
    ("Voss", re.compile(r"\bVoss\b", re.IGNORECASE)),
    ("Hesper", re.compile(r"\bHesper\b", re.IGNORECASE)),
    ("Meridian", re.compile(r"\bMeridian\b", re.IGNORECASE)),
    ("Hollow faction", re.compile(r"\bHOLLOW_(?:ADMIN|WICK|SABLE|TEO|THISTLE|MOURNER|GRUNT_[MF])\b|\bHollow\s+Cathedral\b|\bHollow/Meridian\b", re.IGNORECASE)),
    ("Octave (faction/cast)", re.compile(r"\bOctave\b")),
    ("Scrapped Rejuv cameo", re.compile(r"\b(?:Venam|Melia|Alexandra)\b", re.IGNORECASE)),
)

# Explicit ban/compliance lines are allowed to name banned tokens so rules stay explicit.
EXPLICIT_BAN_LINE_RE = re.compile(
    r"PERMANENTLY REMOVED|PERMANENTLY SCRAPPED|BANNED|purged\s+`?c4cf93e3|archive_pre_reboot\.md|Never\s+(?:pitch|mention|resurrect)",
    re.IGNORECASE,
)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def collect_files(root: Path) -> dict[str, Path]:
    files: dict[str, Path] = {}
    for entry in SYNC_ENTRIES:
        target = root / entry
        if not target.exists():
            continue
        if target.is_file():
            files[entry] = target
        else:
            for p in sorted(target.rglob("*")):
                if p.is_file() and "__pycache__" not in p.parts and not p.name.endswith(".pyc"):
                    files[str(p.relative_to(root))] = p
    return files


def copy_bundle(src: Path, dst: Path) -> int:
    src_files = collect_files(src)
    dst_files = collect_files(dst)
    changed = 0
    for rel, sp in src_files.items():
        dp = dst / rel
        if not dp.exists() or sha256(sp) != sha256(dp):
            dp.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(sp, dp)
            changed += 1
    for rel, dp in dst_files.items():
        if rel not in src_files:
            dp.unlink()
            changed += 1
    return changed


def validate_index() -> tuple[list[str], int]:
    errors: list[str] = []
    if not INDEX_FILE.exists():
        return [f"Missing manifest: {INDEX_FILE}"], 0

    entries: list[tuple[int, dict]] = []
    seen_ids: set[str] = set()
    for lineno, raw in enumerate(INDEX_FILE.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"index.jsonl:{lineno}: invalid JSON ({exc})")
            continue
        if not isinstance(obj, dict):
            errors.append(f"index.jsonl:{lineno}: entry must be a JSON object")
            continue
        missing = REQUIRED_INDEX_KEYS - set(obj.keys())
        if missing:
            errors.append(f"index.jsonl:{lineno}: missing keys {sorted(missing)}")
            continue
        eid = obj["id"]
        if not isinstance(eid, str) or not eid:
            errors.append(f"index.jsonl:{lineno}: invalid id")
            continue
        if eid in seen_ids:
            errors.append(f"index.jsonl:{lineno}: duplicate id '{eid}'")
        seen_ids.add(eid)
        if obj["status"] not in VALID_STATUSES:
            errors.append(f"index.jsonl:{lineno}: invalid status '{obj['status']}' (expected {sorted(VALID_STATUSES)})")
        target = (BRAIN_DIR / obj["path"]).resolve()
        if not target.exists():
            errors.append(f"index.jsonl:{lineno}: path does not exist -> {obj['path']}")
        entries.append((lineno, obj))

    for lineno, obj in entries:
        for edge_key in EDGE_KEYS:
            if edge_key not in obj:
                continue
            vals = obj[edge_key]
            if not isinstance(vals, list) or not all(isinstance(v, str) for v in vals):
                errors.append(f"index.jsonl:{lineno}: '{edge_key}' must be a list of IDs")
                continue
            for ref_id in vals:
                if ref_id not in seen_ids:
                    errors.append(f"index.jsonl:{lineno}: '{edge_key}' references unknown id '{ref_id}'")

    return errors, len(entries)


def check_pre_reboot_leaks() -> list[str]:
    errors: list[str] = []
    active_md_files: list[Path] = []
    for rel_path in (BRAIN_DIR / "SKILL.md", HANDOFF_FILE):
        if rel_path.exists():
            active_md_files.append(rel_path)
    for folder in (BRAIN_DIR / "references", BRAIN_DIR / "playbooks"):
        if not folder.exists():
            continue
        for p in sorted(folder.glob("*.md")):
            if p.name == "archive_pre_reboot.md":
                continue
            active_md_files.append(p)

    for path in active_md_files:
        rel = path.relative_to(BRAIN_DIR)
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if EXPLICIT_BAN_LINE_RE.search(line):
                continue
            for label, pat in PRE_REBOOT_PATTERNS:
                if pat.search(line):
                    snippet = line.strip()[:90]
                    errors.append(f"Pre-reboot leak ({label}) in {rel}:{lineno}: {snippet}")
    return errors


def check_forbidden_git(repo_path: Path) -> list[str]:
    if not repo_path.exists():
        return []
    proc = subprocess.run(
        ["git", "-C", str(repo_path), "status", "--porcelain"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return [f"git status failed in {repo_path}: {proc.stderr.strip()}"]
    bad: list[str] = []
    for line in proc.stdout.splitlines():
        if len(line) < 4:
            continue
        status = line[:2]
        rel = line[3:].strip().strip('"')
        if status[0] not in (" ", "?"):
            for suffix in FORBIDDEN_STAGE_SUFFIXES:
                if rel == suffix or rel.endswith("/" + suffix):
                    bad.append(f"Forbidden file STAGED in {repo_path}: {rel}")
    return bad


def run_check(wt_path: Path) -> int:
    errors: list[str] = []

    idx_errors, idx_count = validate_index()
    errors.extend(idx_errors)

    errors.extend(check_pre_reboot_leaks())

    if not ROOT_GEMINI_MD.exists():
        errors.append(f"Missing root GEMINI.md: {ROOT_GEMINI_MD}")
    else:
        gtext = ROOT_GEMINI_MD.read_text(encoding="utf-8")
        if "## Work Efficiently" not in gtext or "Every turn re-sends the whole conversation" not in gtext:
            errors.append("Root GEMINI.md missing verbatim v2.35 Work Efficiently rule")
        for req_hdr in (
            "## Uncompromising Craft, Authentic Research & Honest Pushback",
            "## Durable Memory & Smart Chat Rotation",
            "## Project Orchestrator Mode",
        ):
            if req_hdr not in gtext:
                errors.append(f"Root GEMINI.md missing startup section: {req_hdr}")

    for rel_check in ("SKILL.md", "index.jsonl", "playbooks/sprite_pixel_hygiene.md", "playbooks/media_budget_and_subagents.md"):
        p = BRAIN_DIR / rel_check
        if p.exists():
            txt = p.read_text(encoding="utf-8")
            if "Law 33" in txt:
                errors.append(f"Ghost 'Law 33' reference in {rel_check}")
            if "rotate to a fresh chat per milestone" in txt.lower():
                errors.append(f"Stale per-milestone rotation rule in {rel_check}")

    if not HANDOFF_FILE.exists():
        errors.append(f"Missing handoff file: {HANDOFF_FILE}")
    else:
        text = HANDOFF_FILE.read_text(encoding="utf-8")
        lines = text.splitlines()
        if len(lines) > MAX_HANDOFF_LINES:
            errors.append(f"CURRENT_HANDOFF.md has {len(lines)} lines (max {MAX_HANDOFF_LINES})")
        for sec in REQUIRED_HANDOFF_SECTIONS:
            if sec not in text:
                errors.append(f"CURRENT_HANDOFF.md missing required section: {sec}")

    if not SKILL_DIR.exists():
        errors.append(f"Missing installed skill dir: {SKILL_DIR}")
    if not BRAIN_DIR.exists():
        errors.append(f"Missing repo brain dir: {BRAIN_DIR}")

    if SKILL_DIR.exists() and BRAIN_DIR.exists():
        skill_files = collect_files(SKILL_DIR)
        repo_files = collect_files(BRAIN_DIR)
        only_skill = sorted(set(skill_files) - set(repo_files))
        only_repo = sorted(set(repo_files) - set(skill_files))
        diff_files = sorted(
            rel
            for rel in set(skill_files) & set(repo_files)
            if sha256(skill_files[rel]) != sha256(repo_files[rel])
        )
        if only_skill:
            errors.append(f"Only in installed skill: {', '.join(only_skill)}")
        if only_repo:
            errors.append(f"Only in repo gemini_brain/: {', '.join(only_repo)}")
        if diff_files:
            errors.append(f"Byte-diff between skill and gemini_brain/: {', '.join(diff_files)}")

    for path in (REPO_DIR, wt_path):
        errors.extend(check_forbidden_git(path))

    kanban_cli = REPO_DIR / "docs" / "kanban" / "kanban.py"
    if kanban_cli.exists():
        kproc = subprocess.run(
            [sys.executable, "-I", str(kanban_cli), "check"],
            capture_output=True,
            text=True,
            check=False,
        )
        if kproc.returncode != 0:
            msg = (kproc.stderr or kproc.stdout).strip().splitlines()
            errors.append(f"Kanban board check failed: {' | '.join(msg[:4])}")

    # Hard red-gate on Gemini-owned v8 docs (Bible & Review Packet) against design/V8_SPEC.md
    for label, root_dir in (("repo", REPO_DIR), ("pf_wt", wt_path)):
        v8_audit = root_dir / "tools" / "audit" / "v8_spec.py"
        if not v8_audit.exists():
            continue
        vproc = subprocess.run(
            [sys.executable, "-I", str(v8_audit), "--theirs"],
            cwd=str(root_dir),
            capture_output=True,
            text=True,
            check=False,
        )
        out = (vproc.stdout or "").strip()
        m_theirs = re.search(r"(\d+)\s+lines?\s+of\s+Gemini's\s+to\s+bring\s+up\s+to\s+date", out)
        if vproc.returncode != 0 or not m_theirs or int(m_theirs.group(1)) > 0:
            first_lines = [ln for ln in out.splitlines() if ln.strip()][:4]
            errors.append(
                f"v8_spec.py --theirs drift in {label}: {' | '.join(first_lines) or vproc.stderr.strip()}"
            )

    if errors:
        print("CHECK_BRAIN FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    line_count = len(HANDOFF_FILE.read_text(encoding="utf-8").splitlines())
    skill_count = len(collect_files(SKILL_DIR))
    print(
        f"CHECK_BRAIN PASSED: index.jsonl={idx_count} entries OK, 0 pre-reboot leaks, "
        f"{skill_count} brain files byte-identical, CURRENT_HANDOFF.md={line_count}/{MAX_HANDOFF_LINES} lines, "
        "GEMINI.md OK, kanban_board OK, v8_spec(--theirs)=0 OK, 0 forbidden staged files."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Run all validations (default)")
    mode.add_argument("--push-to-repo", action="store_true", help="Mirror installed prismfall-brain -> gemini_brain/")
    mode.add_argument("--pull-to-skill", action="store_true", help="Mirror gemini_brain/ -> installed prismfall-brain")
    parser.add_argument("--wt", type=Path, default=Path("/home/antigravity/pf_wt"), help="Clean push worktree path")
    args = parser.parse_args()

    if args.push_to_repo:
        n = copy_bundle(SKILL_DIR, BRAIN_DIR)
        print(f"Mirrored prismfall-brain -> gemini_brain/ ({n} file(s) updated).")
        return 0
    if args.pull_to_skill:
        n = copy_bundle(BRAIN_DIR, SKILL_DIR)
        print(f"Mirrored gemini_brain/ -> prismfall-brain ({n} file(s) updated). Remember to persist via save_skill/update_skill!")
        return 0
    return run_check(args.wt)


if __name__ == "__main__":
    sys.exit(main())
