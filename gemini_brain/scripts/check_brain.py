#!/usr/bin/env python3
"""Zero-dependency validator & sync tool for Pokémon Prismfall's durable brain.

Validates:
  1. index.jsonl schema, unique IDs, resolved file paths, and edge references.
  2. Zero retired pre-reboot character/faction leaks in active brain files
     (outside explicit ban/compliance lines and references/archive_pre_reboot.md).
  3. Zero stale retired-doc pointers (art/HANDOFF_GEMINI.md, story/15_COMEDY.md,
     dead conversation-UUID scratch paths) in active brain files.
  4. CURRENT_HANDOFF.md exists, <= 80 lines, and has all required sections.
  5. Root GEMINI.md exists and contains the required orchestrator sections.
  6. Zero forbidden never-stage files staged in repo or /home/antigravity/pf_wt.
  7. Exact byte-for-byte sync between ~/.gemini/skills/prismfall-brain/ and
     <repo>/gemini_brain/ (SKILL.md, index.jsonl, references/, playbooks/, scripts/)
     and no stale orphan CURRENT_HANDOFF.md inside the static skill directory.
  8. Living Kanban board check (`docs/kanban/kanban.py check`), when present.

Usage:
  python3 gemini_brain/scripts/check_brain.py --check
  python3 gemini_brain/scripts/check_brain.py --check --skip-skill-sync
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

DEFAULT_SKILL_DIR = Path("/home/antigravity/.gemini/skills/prismfall-brain")
DEFAULT_REPO_DIR = Path(__file__).resolve().parents[2]
MAX_HANDOFF_LINES = 80

REQUIRED_HANDOFF_SECTIONS = (
    "## Verified Repo State",
    "## Active Milestone",
    "## Exact Technical State",
    "## Next Milestone",
)

REQUIRED_REPO_GEMINI_SECTIONS = (
    "## Project Orchestrator Mode",
    "## Hard Platform & Safety Invariants",
    "## Durable Memory & Smart Chat Rotation",
)

FORBIDDEN_STAGE_SUFFIXES = (
    "maps_out/Data/MapInfos.rxdata",
    "mapgen/ruby/021_QuietWard.rb",
    "prismfall_velmora.png",
    "proof_cache.json",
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
    (
        "Hollow faction",
        re.compile(
            r"\bHOLLOW_(?:ADMIN|WICK|SABLE|TEO|THISTLE|MOURNER|GRUNT_[MF])\b|\bHollow\s+Cathedral\b|\bHollow/Meridian\b",
            re.IGNORECASE,
        ),
    ),
    ("Octave (faction/cast)", re.compile(r"\bOctave\b")),
    ("Scrapped Rejuv cameo", re.compile(r"\b(?:Venam|Melia|Alexandra)\b", re.IGNORECASE)),
)

# Stale/dead doc pointers that should never creep back into active brain files.
STALE_POINTER_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("Stale Nov 2026 art/HANDOFF_GEMINI.md pointer", re.compile(r"art/HANDOFF_GEMINI\.md")),
    ("Superseded story/15_COMEDY.md pointer", re.compile(r"story/15_COMEDY\.md")),
    ("Dead conversation-UUID scratch path", re.compile(r"4123a7e48787cfdd82db6b2f78ce71b9")),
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


def validate_index(brain_dir: Path) -> tuple[list[str], int]:
    index_file = brain_dir / "index.jsonl"
    errors: list[str] = []
    if not index_file.exists():
        return [f"Missing manifest: {index_file}"], 0

    entries: list[tuple[int, dict]] = []
    seen_ids: set[str] = set()
    for lineno, raw in enumerate(index_file.read_text(encoding="utf-8").splitlines(), start=1):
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
            errors.append(
                f"index.jsonl:{lineno}: invalid status '{obj['status']}' (expected {sorted(VALID_STATUSES)})"
            )
        target = (brain_dir / obj["path"]).resolve()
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


def check_active_brain_hygiene(brain_dir: Path) -> list[str]:
    errors: list[str] = []
    handoff_file = brain_dir / "CURRENT_HANDOFF.md"
    active_md_files: list[Path] = []
    for rel_path in (brain_dir / "SKILL.md", handoff_file):
        if rel_path.exists():
            active_md_files.append(rel_path)
    for folder in (brain_dir / "references", brain_dir / "playbooks"):
        if not folder.exists():
            continue
        for p in sorted(folder.glob("*.md")):
            if p.name.startswith("archive_"):
                continue
            active_md_files.append(p)

    for path in active_md_files:
        rel = path.relative_to(brain_dir)
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            for label, pat in STALE_POINTER_PATTERNS:
                if pat.search(line):
                    errors.append(f"{label} in {rel}:{lineno}: {line.strip()[:90]}")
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


def run_check(repo_dir: Path, skill_dir: Path, wt_path: Path, skip_skill_sync: bool) -> int:
    brain_dir = repo_dir / "gemini_brain"
    handoff_file = brain_dir / "CURRENT_HANDOFF.md"
    root_gemini_md = repo_dir / "GEMINI.md"
    errors: list[str] = []

    idx_errors, idx_count = validate_index(brain_dir)
    errors.extend(idx_errors)

    errors.extend(check_active_brain_hygiene(brain_dir))

    if not root_gemini_md.exists():
        errors.append(f"Missing root GEMINI.md: {root_gemini_md}")
    else:
        gtext = root_gemini_md.read_text(encoding="utf-8")
        for req_hdr in REQUIRED_REPO_GEMINI_SECTIONS:
            if req_hdr not in gtext:
                errors.append(f"Root GEMINI.md missing required section: {req_hdr}")

    for rel_check in (
        "SKILL.md",
        "index.jsonl",
        "playbooks/sprite_pixel_hygiene.md",
        "playbooks/media_budget_and_subagents.md",
    ):
        p = brain_dir / rel_check
        if p.exists():
            txt = p.read_text(encoding="utf-8")
            if "Law 33" in txt:
                errors.append(f"Ghost 'Law 33' reference in {rel_check}")
            if "rotate to a fresh chat per milestone" in txt.lower():
                errors.append(f"Stale per-milestone rotation rule in {rel_check}")

    if not handoff_file.exists():
        errors.append(f"Missing handoff file: {handoff_file}")
    else:
        text = handoff_file.read_text(encoding="utf-8")
        lines = text.splitlines()
        if len(lines) > MAX_HANDOFF_LINES:
            errors.append(f"CURRENT_HANDOFF.md has {len(lines)} lines (max {MAX_HANDOFF_LINES})")
        for sec in REQUIRED_HANDOFF_SECTIONS:
            if sec not in text:
                errors.append(f"CURRENT_HANDOFF.md missing required section: {sec}")

    if not brain_dir.exists():
        errors.append(f"Missing repo brain dir: {brain_dir}")

    skill_count = len(collect_files(brain_dir))
    if not skip_skill_sync:
        if not skill_dir.exists():
            errors.append(f"Missing installed skill dir: {skill_dir}")
        elif brain_dir.exists():
            orphan_handoff = skill_dir / "CURRENT_HANDOFF.md"
            if orphan_handoff.exists():
                errors.append(
                    f"Stale orphan {orphan_handoff} exists in static skill dir "
                    "(live CURRENT_HANDOFF.md belongs only in repo gemini_brain/)"
                )
            skill_files = collect_files(skill_dir)
            repo_files = collect_files(brain_dir)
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
            skill_count = len(skill_files)

    for path in (repo_dir, wt_path):
        errors.extend(check_forbidden_git(path))

    kanban_cli = repo_dir / "docs" / "kanban" / "kanban.py"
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

    if errors:
        print("CHECK_BRAIN FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    line_count = len(handoff_file.read_text(encoding="utf-8").splitlines())
    sync_note = "skill-sync skipped" if skip_skill_sync else f"{skill_count} brain files byte-identical"
    print(
        f"CHECK_BRAIN PASSED: index.jsonl={idx_count} entries OK, 0 leaks/stale-pointers, "
        f"{sync_note}, CURRENT_HANDOFF.md={line_count}/{MAX_HANDOFF_LINES} lines, "
        "GEMINI.md OK, kanban_board OK, 0 forbidden staged files."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Run all validations (default)")
    mode.add_argument("--push-to-repo", action="store_true", help="Mirror installed prismfall-brain -> gemini_brain/")
    mode.add_argument("--pull-to-skill", action="store_true", help="Mirror gemini_brain/ -> installed prismfall-brain")
    parser.add_argument("--repo", type=Path, default=DEFAULT_REPO_DIR, help="Path to prismfall repo root")
    parser.add_argument("--skill-dir", type=Path, default=DEFAULT_SKILL_DIR, help="Path to installed skill dir")
    parser.add_argument("--wt", type=Path, default=Path("/home/antigravity/pf_wt"), help="Clean push worktree path")
    parser.add_argument("--skip-skill-sync", action="store_true", help="Skip installed skill comparison (for PR/CI checks)")
    args = parser.parse_args()

    brain_dir = args.repo / "gemini_brain"
    if args.push_to_repo:
        n = copy_bundle(args.skill_dir, brain_dir)
        print(f"Mirrored prismfall-brain -> gemini_brain/ ({n} file(s) updated).")
        return 0
    if args.pull_to_skill:
        n = copy_bundle(brain_dir, args.skill_dir)
        orphan = args.skill_dir / "CURRENT_HANDOFF.md"
        if orphan.exists():
            orphan.unlink()
            print("Removed stale orphan CURRENT_HANDOFF.md from installed skill dir.")
        print(
            f"Mirrored gemini_brain/ -> prismfall-brain ({n} file(s) updated). "
            "Remember to persist via save_skill/update_skill!"
        )
        return 0
    return run_check(args.repo, args.skill_dir, args.wt, args.skip_skill_sync)


if __name__ == "__main__":
    sys.exit(main())
