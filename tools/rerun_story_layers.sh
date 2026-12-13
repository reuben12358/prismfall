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
# content vs format: a spec whose parsed YAML equals the committed one builds the same map
"$PY" -I - <<'EOF'
import subprocess, yaml
files = [l[3:] for l in subprocess.run(['git', 'status', '--short', 'mapgen/specs'], capture_output=True,
                                       text=True).stdout.splitlines() if l[:2].strip() == 'M']
content = []
for f in files:
    old = list(yaml.safe_load_all(subprocess.run(['git', 'show', 'HEAD:' + f], capture_output=True, text=True).stdout))
    new = list(yaml.safe_load_all(open(f, encoding='utf-8')))
    if old != new:
        content.append(f)
print('--- of those, content changed (the rest are formatting only): %d' % len(content))
for f in content: print('    ' + f)
EOF
exit $rc_all
