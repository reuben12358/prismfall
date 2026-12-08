#!/usr/bin/env bash
set -euo pipefail

# Rebuild design/WALKTHROUGH.md end-to-end from live Prismfall data and run verify.py.
# Env overrides:
#   PRISMFALL_ROOT      repo root (defaults to parent of tools/walkthrough)
#   PRISMFALL_BASE_PBS  base Essentials PBS dir (defaults to /home/antigravity/pf_engine_run/game/PBS)
#   WT_TMP              JSON dump cache dir (defaults to /tmp/wt)
#   PYTHON              Python 3 binary with PyYAML (defaults to /usr/bin/python3)

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="${PRISMFALL_ROOT:-$(cd "$SCRIPT_DIR/../.." && pwd)}"
PYTHON="${PYTHON:-/usr/bin/python3}"
export PRISMFALL_ROOT="$REPO_ROOT"
export WT_TMP="${WT_TMP:-/tmp/wt}"
export PRISMFALL_BASE_PBS="${PRISMFALL_BASE_PBS:-/home/antigravity/pf_engine_run/game/PBS}"

mkdir -p "$WT_TMP"

echo "==> [1/8] Extracting names, fields & map names..."
"$PYTHON" "$SCRIPT_DIR/names.py"

echo "==> [2/8] Extracting wild encounters & badge tiers..."
"$PYTHON" "$SCRIPT_DIR/parse_enc.py"

echo "==> [3/8] Extracting compiled trainers (pbs/trainers.txt + pbs/trainers_trials.txt)..."
"$PYTHON" "$SCRIPT_DIR/parse_tr.py"

echo "==> [4/8] Scanning all compiled Map*.rxdata events..."
"$PYTHON" "$SCRIPT_DIR/scan_maps2.py"

echo "==> [5/8] Extracting all live Trials quests from Ruby plugins..."
"$PYTHON" "$SCRIPT_DIR/parse_quests.py"

echo "==> [6/8] Extracting all live EventMons from Ruby plugins..."
"$PYTHON" "$SCRIPT_DIR/parse_eventmons.py"

echo "==> [7/8] Extracting Mega Stones & Z-Crystals..."
"$PYTHON" "$SCRIPT_DIR/parse_stones.py"

echo "==> [8/8] Rendering design/WALKTHROUGH.md & syncing template_render.md..."
"$PYTHON" "$SCRIPT_DIR/gen.py" "$SCRIPT_DIR/template.md" "$REPO_ROOT/design/WALKTHROUGH.md"
cp "$REPO_ROOT/design/WALKTHROUGH.md" "$SCRIPT_DIR/template_render.md"

echo "==> Running verify.py..."
"$PYTHON" "$SCRIPT_DIR/verify.py"
