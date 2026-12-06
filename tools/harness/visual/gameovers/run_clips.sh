#!/usr/bin/env bash
# The game-over clips of one engine run (docs/gameovers/). The slot lock pattern is .agent_core.md's.
#   bash tools/harness/visual/gameovers/run_clips.sh <a|b> <key,key,...> [map ids to copy ...]
# Frames go to /tmp/goc/frames/<key> (build the GIFs with make_go_gif.py, then delete them); the log to /tmp/goc/logs.
set -u
KIT="$(cd "$(dirname "$0")/../../../.." && pwd)"; cd "$KIT" || exit 1
slot="$1"; keys="$2"; shift 2
if [[ "$slot" == "a" ]]; then RUN=/home/claude/run_intro; DN=178; LOCK=/tmp/run_intro.lock
else RUN=/home/claude/run_intro_b; DN=179; LOCK=/tmp/run_intro_b.lock; fi
if mkdir "$LOCK" 2>/dev/null; then trap 'rmdir "$LOCK"' EXIT
  cp maps_out/Data/system_prismfall.txt "$RUN/game/Data/"
  for m in "$@"; do cp "maps_out/Data/Map$(printf %03d "$m").rxdata" "$RUN/game/Data/"; done
  GO_KEYS="$keys" RUN=$RUN DISPLAY_NUM=$DN RUN_TIMEOUT="${RUN_TIMEOUT:-1500}" \
    bash tools/harness/visual/intro/run_intro.sh --capture "$KIT/tools/harness/visual/gameovers/010_GameOverClips.rb" --plan go_clips \
    > /tmp/goc/logs/last_run_$slot.txt 2>&1
  mkdir -p /tmp/goc/frames /tmp/goc/logs
  cp "$RUN/frames/demo.log" "/tmp/goc/logs/demo_$(date +%H%M%S)_${keys//,/_}.log" 2>/dev/null
  cp "$RUN/frames/demo.log" /tmp/goc/logs/demo_last_$slot.log 2>/dev/null
  for d in "$RUN"/frames/tap_go_*/; do [[ -d "$d" ]] || continue; n="$(basename "$d")"; k="${n#tap_go_}"
    rm -rf "/tmp/goc/frames/$k"; mv "$d" "/tmp/goc/frames/$k"; rm -rf "$RUN/captures_keep/$n" "$RUN/game/Captures/$n"; done
  tail -5 "$RUN/engine_stdout.txt" > /tmp/goc/logs/engine_tail_$slot.txt 2>/dev/null
  echo "ran $keys on slot $slot"
else echo busy; fi
