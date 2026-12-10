#!/usr/bin/env bash
# Are the three copies of every map the same game?
#
#     story layers (mapgen/layouts/story_*.py)  ->  specs (mapgen/specs/*.yaml)  ->  built maps (maps_out/Data/Map*.rxdata)
#
# A spec committed without every layer applied, a spec edited by hand where a layer owns the event, or a built map
# made from other specs than the committed ones all ship a game that differs from what the sources say. This script
# measures both gaps on the committed tree:
#
#   1. rebuilds every map from the committed specs and lists the built maps that change
#   2. re-runs every story layer and lists the specs that change (tools/spec_drift.py says which changes are real)
#
# By default the tree is put back as it was and the two lists are the result (exit 1 when either is not empty).
# With --keep the regenerated specs and the maps built from them are left in place, ready to review and commit.
#
# usage: bash tools/check_build_sync.sh [--keep]        (about six minutes; needs mapgen/specs and maps_out clean)
set -u
cd "$(dirname "$0")/.." || exit 2
KEEP=0
[ "${1:-}" = "--keep" ] && KEEP=1
PY=/usr/bin/python3
[ -x "$PY" ] || PY=python3
GENERATED="maps_out mapgen/puzzles/proof_cache.json"       # what a build writes besides the maps

if [ -n "$(git status --porcelain mapgen/specs maps_out)" ]; then
  echo "mapgen/specs or maps_out has uncommitted changes: commit or stash them first."
  git status --short mapgen/specs maps_out | head -10
  exit 2
fi

echo "== 1. built maps against the committed specs"
( cd mapgen && "$PY" -I build.py --no-preview > /tmp/check_build_sync_build.log 2>&1 ) || {
  echo "the build failed; see /tmp/check_build_sync_build.log"; tail -5 /tmp/check_build_sync_build.log
  git checkout -q -- $GENERATED; exit 2; }
stale=$(git status --porcelain maps_out/Data | grep -c 'Map[0-9]*\.rxdata')
git status --porcelain maps_out/Data | grep 'Map[0-9]*\.rxdata' | sed 's|.*maps_out/Data/||' | tr '\n' ' '
echo
echo "built maps that differ from a fresh build of their committed spec: $stale"
git checkout -q -- $GENERATED

echo
echo "== 2. committed specs against the story layers"
bash tools/rerun_story_layers.sh > /tmp/check_build_sync_layers.log 2>&1 || {
  echo "a layer failed; see /tmp/check_build_sync_layers.log"; grep -A3 'LAYER FAILED' /tmp/check_build_sync_layers.log; }
"$PY" -I tools/spec_drift.py -v | grep -v 'formatting only$'
real=$("$PY" -I tools/spec_drift.py | tail -1 | sed 's/[^0-9]*\([0-9]*\) in substance.*/\1/')

if [ "$KEEP" = 1 ]; then
  echo
  echo "== --keep: building the maps from the re-run specs"
  ( cd mapgen && "$PY" -I build.py --no-preview > /tmp/check_build_sync_build.log 2>&1 ) || echo "the build failed; see /tmp/check_build_sync_build.log"
  git checkout -q -- mapgen/puzzles/proof_cache.json 2>/dev/null
  echo "left in the tree: $(git status --porcelain mapgen/specs | wc -l) specs, $(git status --porcelain maps_out | wc -l) built files"
else
  git checkout -q -- mapgen/specs
fi

echo
if [ "$stale" = 0 ] && [ "${real:-0}" = 0 ]; then
  echo "IN SYNC: layers, specs and built maps agree."
  exit 0
fi
echo "OUT OF SYNC: $stale built maps, ${real:-?} specs. Run with --keep, review the diff, commit specs and maps together."
exit 1
