#!/usr/bin/env python3
"""Verify and sync Pokémon Prismfall durable brain & live handoff state.

Usage:
  python3 gemini_brain/scripts/sync_brain.py --check
  python3 gemini_brain/scripts/sync_brain.py --push-to-repo
  python3 gemini_brain/scripts/sync_brain.py --pull-to-skill
"""

from __future__ import annotations

import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path("/home/antigravity/.gemini/skills/prismfall-brain")
REPO_DIR = Path("/home/antigravity/reuben12358/prismfall")
BRAIN_DIR = REPO_DIR / "gemini_brain"
HANDOFF_FILE = BRAIN_DIR / "CURRENT_HANDOFF.md"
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

SYNC_ENTRIES = ("SKILL.md", "references", "scripts")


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
        # Flag any staged (index != ' ' and != '?') forbidden file
        if status[0] not in (" ", "?"):
            for suffix in FORBIDDEN_STAGE_SUFFIXES:
                if rel == suffix or rel.endswith("/" + suffix):
                    bad.append(f"Forbidden file STAGED in {repo_path}: {rel}")
    return bad


def run_check(wt_path: Path) -> int:
    errors: list[str] = []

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

    if not HANDOFF_FILE.exists():
        errors.append(f"Missing handoff file: {HANDOFF_FILE}")
    else:
        text = HANDOFF_FILE.read_text(encoding="utf-8")
        lines = text.splitlines()
        if len(lines) > MAX_HANDOFF_LINES:
            errors.append(
                f"CURRENT_HANDOFF.md has {len(lines)} lines (max {MAX_HANDOFF_LINES})"
            )
        for sec in REQUIRED_HANDOFF_SECTIONS:
            if sec not in text:
                errors.append(f"CURRENT_HANDOFF.md missing required section: {sec}")

    for path in (REPO_DIR, wt_path):
        errors.extend(check_forbidden_git(path))

    if errors:
        print("SYNC_BRAIN CHECK FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    line_count = len(HANDOFF_FILE.read_text(encoding="utf-8").splitlines())
    skill_count = len(collect_files(SKILL_DIR))
    print(
        f"SYNC_BRAIN CHECK PASSED: {skill_count} brain files byte-identical, "
        f"CURRENT_HANDOFF.md={line_count}/{MAX_HANDOFF_LINES} lines, 0 forbidden staged files."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Verify sync, handoff cap, and git guard")
    mode.add_argument(
        "--push-to-repo",
        action="store_true",
        help="Mirror installed prismfall-brain skill -> repo gemini_brain/",
    )
    mode.add_argument(
        "--pull-to-skill",
        action="store_true",
        help="Mirror repo gemini_brain/ -> installed prismfall-brain skill (then call update_skill)",
    )
    parser.add_argument(
        "--wt",
        type=Path,
        default=Path("/home/antigravity/pf_wt"),
        help="Clean push worktree path to check for forbidden staged files",
    )
    args = parser.parse_args()

    if args.check:
        return run_check(args.wt)
    if args.push_to_repo:
        n = copy_bundle(SKILL_DIR, BRAIN_DIR)
        print(f"Mirrored prismfall-brain -> gemini_brain/ ({n} file(s) updated).")
        return 0
    if args.pull_to_skill:
        n = copy_bundle(BRAIN_DIR, SKILL_DIR)
        print(
            f"Mirrored gemini_brain/ -> prismfall-brain ({n} file(s) updated). "
            "Remember to persist via update_skill!"
        )
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
