#!/usr/bin/env bash
# Re-apply every story layer to the specs (after Gemini regenerates a map, or after a merge), then report what changed.
# Layers only add/replace events by name; base layouts (story_places*.py, Gemini's layouts) are NOT run here.
# Usage: bash tools/rerun_story_layers.sh        (prints layers that failed, then `git status --short mapgen/specs`)
set -u
cd "$(dirname "$0")/../mapgen" || exit 1
SKIP="story_places.py story_places_v2.py story_places_ch16.py"
rc_all=0
PY="/usr/bin/python3"
[ -x "$PY" ] || PY="python3"
for l in layouts/story_*.py; do
  b=$(basename "$l")
  case " $SKIP " in *" $b "*) continue;; esac
  if [ "$b" = story_early.py ]; then
    out=$(timeout 300 "$PY" -I -c "import sys,runpy; sys.path.insert(0,'layouts'); sys.argv=['$l']; runpy.run_path('$l', run_name='__main__')" 2>&1)
  else
    out=$(timeout 300 "$PY" -I "$l" 2>&1)
  fi
  rc=$?
  if [ $rc -ne 0 ]; then echo "LAYER FAILED: $b (rc=$rc)"; echo "$out" | tail -3; rc_all=1; fi
done
cd ..
echo "--- specs changed by the re-run (none = every layer was already applied):"
git status --short mapgen/specs
exit $rc_all
