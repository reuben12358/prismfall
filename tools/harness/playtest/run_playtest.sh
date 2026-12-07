#!/usr/bin/env bash
#===============================================================================
# Prismfall REAL-ENGINE playtest (Linux, headless). Dev tool only.
# A fresh copy of the base project gets the packaged kit exactly as README.md says
# (unzip dist/Prismfall_DevKit.zip, copy Plugins/ PBS/ Data/ Graphics/ in), then the
# dev-only "ZZ Playtest Bot" plugin plays it (see 001_PlaytestBot.rb).
#
#   bash run_playtest.sh assemble   # package, fresh copy, apply the kit, add the bot
#   bash run_playtest.sh install    # 1st Debug boot (compiles), New Game -> install offer -> quit
#   bash run_playtest.sh play       # restart, New Game, Debug > Files > Install (no-op), prologue
#   bash run_playtest.sh route1     # dev shortcut: start on Route 1 after K1, walk into its trainers
#   bash run_playtest.sh ch1        # resume at Route 1 (state as after K1) and play Chapter 1 to Briarwick
#   bash run_playtest.sh narrative  # Debug > Prismfall Core > Show Core status (Core's narrative self-check)
#   bash run_playtest.sh update     # mid-run kit update: package, copy the new kit over the game (as a user would)
#   bash run_playtest.sh reinstall  # Continue the autosave, Debug > Files > Install Prismfall maps, quit (restart)
#   bash run_playtest.sh resume     # Continue the autosave and carry on with the plan
#   bash run_playtest.sh checks     # dev shortcut: glyph lines + quest log + every trainer added 2026-11-17
#   python3 make_playtest_media.py  # shots + GIF -> docs/playtest/
#
# Needs the mkxp-z build from tools/harness/visual/run_engine_capture.sh (build step).
# Test-copy-only changes: the bot plugin, mkxp.json (Ruby stdlib path, no vsync, own
# save folder "Prismfall Playtest", override: PLAY_APP) and the Linux engine binary. Nothing else is patched.
# The engine runs with a TZ whose local time is about 13:00 (override: PLAY_TZ) so Essentials' day/night tint
# shows the maps by day,
# on its own Xvfb display :147 (override: PLAY_DISPLAY) so it never collides with other engine runs.
#===============================================================================
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
KIT="$(cd "$HERE/../../.." && pwd)"
RUN="${RUN:-/home/claude/run}"
BASE="${BASE:-/home/claude/ref/ebdx_renovation}"
RUBY_HOME="${RUBY_HOME:-/opt/rbenv/versions/3.3.6}"
GAME="$RUN/playtest_game"
APP="${PLAY_APP:-Prismfall Playtest}"                # save/error-log folder name (dataPathApp)
SAVE_DIR="$HOME/.local/share/$APP"

assemble() {
  (cd "$KIT" && bash tools/package.sh)
  rm -rf "$GAME" "$RUN/playtest_kit"; mkdir -p "$GAME" "$RUN/playtest_kit"
  (cd "$BASE" && tar cf - --exclude=.git .) | (cd "$GAME" && tar xf -)
  (cd "$RUN/playtest_kit" && unzip -q "$KIT/dist/Prismfall_DevKit.zip")
  K="$RUN/playtest_kit/Prismfall_DevKit"
  for d in Plugins PBS Data Graphics; do cp -r "$K/$d/." "$GAME/$d/"; done   # README step 2 (merge folders)
  mkdir -p "$GAME/Plugins/ZZ Playtest Bot"
  cp "$HERE/meta.txt" "$HERE/001_PlaytestBot.rb" "$HERE/002_PuzzleBot.rb" "$GAME/Plugins/ZZ Playtest Bot/"   # 002: :ride/:use_from/:shot
  python3 - "$GAME/mkxp.json" "$RUBY_HOME" "$APP" <<'PY'
import sys
p, r, app = sys.argv[1], sys.argv[2], sys.argv[3]; s = open(p, encoding='utf-8').read(); i = s.index('"windowTitle"')
s = s[:i] + ('"rubyLoadpath": ["%s/lib/ruby/3.3.0/x86_64-linux", "%s/lib/ruby/3.3.0"],\n    "vsync": false, '
             '"frameSkip": false, "dataPathApp": "%s",\n    ' % (r, r, app)) + s[i:]
open(p, 'w', encoding='utf-8').write(s)
PY
  cp "$RUN/build/mkxp-z/b/mkxp-z.x86_64" "$GAME/"
  echo "assembled $GAME"
}

# Mid-run kit update: the same README step 2 copy over the existing game (saves and installed Data stay), new bot
update() {
  (cd "$KIT" && bash tools/package.sh)
  rm -rf "$RUN/playtest_kit"; mkdir -p "$RUN/playtest_kit"
  (cd "$RUN/playtest_kit" && unzip -q "$KIT/dist/Prismfall_DevKit.zip")
  K="$RUN/playtest_kit/Prismfall_DevKit"
  for d in Plugins PBS Data Graphics; do cp -r "$K/$d/." "$GAME/$d/"; done
  cp "$HERE/meta.txt" "$HERE/001_PlaytestBot.rb" "$HERE/002_PuzzleBot.rb" "$GAME/Plugins/ZZ Playtest Bot/"
  echo "updated $GAME"
}

# POSIX TZ whose local time is about 13:00 now (POSIX signs are inverted: PLAY5 = UTC-5)
midday_tz() {
  local off=$(( (13 - 10#$(date -u +%H) + 36) % 24 - 12 ))
  echo "PLAY$(( -off ))"
}

session() {
  [[ "$1" == install ]] && rm -rf "$SAVE_DIR"          # a fresh machine: no saves, no logs
  export PLAYBOT_STATE="$RUN/playtest_resume_state.txt"
  if [[ "$1" != resume && "$1" != reinstall ]]; then                          # resume: Continue from the bot's autosave, keep the output
    rm -f "$SAVE_DIR"/Game*.rxdata "$PLAYBOT_STATE"      # New Game must be the first load-screen entry
    rm -rf "$GAME/Playtest"
  fi
  mkdir -p "$RUN/playtest_out"
  local sess="$1"; [[ "$1" == reinstall ]] && sess=resume
  (cd "$GAME" && PLAYBOT_SESSION="$sess" PLAYBOT_REINSTALL="$([[ "$1" == reinstall ]] && echo 1 || echo 0)" TZ="${PLAY_TZ:-$(midday_tz)}" ALSOFT_DRIVERS=null timeout "${TIMEOUT:-2400}" \
     xvfb-run -n "${PLAY_DISPLAY:-147}" -s "-screen 0 1024x768x24" ./mkxp-z.x86_64 debug > "$RUN/playtest_$1_stdout.txt" 2>&1) || true
  o="$1"; [[ "$1" == resume || "$1" == reinstall ]] && o=play; rm -rf "$RUN/playtest_out/$o"
  ln -sfn "$GAME/Playtest" "$RUN/playtest_out/$o"                  # a link, not a copy (frames are big; disk is limited)
  [[ -f "$SAVE_DIR/errorlog.txt" ]] && cp "$SAVE_DIR/errorlog.txt" "$RUN/playtest_out/$o/errorlog_$(date +%H%M%S).txt" && rm -f "$SAVE_DIR/errorlog.txt" || true
  grep -E "FATAL|STUCK|bot error|installer|plan done|finished|END OF RUN" "$RUN/playtest_out/$o/bot.log" || true
}

# Round 4: resume again and again until the plan is done (host restarts, the session TIMEOUT, bot fixes). A [:restore, map,
# label] step quits with restore_request.txt: put that branch's save (made at [:mark, map, label]) back and resume after it.
chain() {
  local n=0
  while (( n < ${CHAIN_MAX:-40} )); do
    n=$((n + 1))
    local req="$RUN/restore_request.txt"
    if [[ -f "$req" ]]; then
      local b="$RUN/branch_$(cat "$req")"
      cp "$b/Game.rxdata" "$SAVE_DIR/Game.rxdata"; cp "$b/state.txt" "$RUN/playtest_resume_state.txt"; rm -f "$req"
      echo "chain: restored branch $(basename "$b") (state $(cat "$RUN/playtest_resume_state.txt"))" | tee -a "$RUN/chain.log"
    fi
    echo "chain: session $n at $(date +%H:%M:%S), state $(cat "$RUN/playtest_resume_state.txt" 2>/dev/null)" | tee -a "$RUN/chain.log"
    session resume | tee -a "$RUN/chain.log"
    local log="$GAME/Playtest/bot.log"
    [[ -f "$RUN/restore_request.txt" ]] && continue
    tail -40 "$log" | grep -qE "plan done|STOPPING|exit after fatal" && { echo "chain: finished: $(tail -40 "$log" | grep -E 'plan done|STOPPING|FATAL' | tail -1)" | tee -a "$RUN/chain.log"; return; }
    [[ -f "$RUN/chain.stop" ]] && { echo "chain: stopped by chain.stop" | tee -a "$RUN/chain.log"; return; }
  done
}

# Stop only this test copy's engine (other engine runs may share the machine)
stop() {
  for p in $(pgrep -f mkxp-z.x86_64 || true); do
    [[ "$(readlink "/proc/$p/cwd" 2>/dev/null)" == "$GAME" ]] && kill "$p" && echo "stopped $p"
  done; true
}

case "${1:-}" in
  assemble) assemble ;;
  update) update ;;
  chain) chain ;;
  stop) stop ;;
  install|play|route1|checks|ch1|resume|reinstall|narrative) session "$1" ;;
  *) echo "usage: $0 assemble | update | install | play | route1 | checks | ch1 | narrative | resume | reinstall | stop"; exit 1 ;;
esac
