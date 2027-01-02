#!/usr/bin/env bash
# Runs every check the repo has and WRITES docs/CHECKS_REPORT.md from what they printed.
#
# The point: a status that is typed by hand ("12/12 suites pass") goes stale with the next commit. This report is only
# ever produced by a run, names the commit it ran on, and lists every failing line. Quote it; do not retype it.
#
#   static checks   the validators and map checks in tools/, a syntax pass over every plugin file, the main-quest
#                   self-test, and one measure (how much of the chapter scripts' dialogue is in the game).
#                   No engine needed.
#   headless suites tools/harness/run_*.rb in the engine test folder PRISM_RUN_DIR (Essentials scripts + plugins,
#                   no window). Skipped, and reported as skipped, when the folder is not there.
#                   The folder must be a copy of the PLAYABLE base project (option A of docs/SETUP.md, Generation 9
#                   Pack 3.3.8; tools/harness/make_run_copy.py builds it). The report names the base the suites ran
#                   on, and a run on anything else is marked as such.
#   --sync          also runs tools/check_build_sync.sh (layers vs specs vs built maps; six more minutes, and it
#                   needs mapgen/specs and maps_out clean).
#
# usage: [PRISM_RUN_DIR=<folder>] bash tools/run_checks.sh [--static] [--sync] [--no-report]
#        --static     static checks only            --no-report   print, do not write docs/CHECKS_REPORT.md
# exit:  0 when nothing failed, 1 otherwise.
#
# The suites compile the PBS in the test folder. When that folder keeps the game's files under *_prismfall names
# beside the base game's (the layout tools/harness/boot.rb documents), they are copied in first, so the suites test
# this tree and not whatever was compiled last.
set -u
cd "$(dirname "$0")/.." || exit 2
ROOT=$PWD
STATIC=0; SYNC=0; WRITE=1
for a in "$@"; do
  case $a in --static) STATIC=1;; --sync) SYNC=1;; --no-report) WRITE=0;; *) echo "unknown option $a"; exit 2;; esac
done
PY=/usr/bin/python3; [ -x "$PY" ] || PY=python3
RUN_DIR=${PRISM_RUN_DIR:-/home/claude/run_trhA}
BASE_LINE=""
LOGS=${TMPDIR:-/tmp}/prismfall_checks
rm -rf "$LOGS"; mkdir -p "$LOGS/out"
ROWS=$LOGS/rows.tsv; : > "$ROWS"
# what the checks run on: uncommitted changes to the game itself, counted before anything is run or regenerated
GAME_DIRS="plugins pbs mapgen/specs mapgen/layouts mapgen/ruby maps_out"
dirty=$(git status --porcelain -- $GAME_DIRS | grep -vc '^??')
FAILS=$LOGS/fails.md; : > "$FAILS"
nfail=0; nrun=0; nskip=0

# record NAME STATUS SUMMARY   (status: PASS, FAIL, SKIP)
record() {
  printf '%s\t%s\t%s\n' "$1" "$2" "$(printf '%s' "$3" | sed "s|$ROOT/||g" | tr '\t|' '  ' | cut -c1-150)" >> "$ROWS"
  printf '%-26s %-5s %s\n' "$1" "$2" "$(printf '%s' "$3" | cut -c1-110)"
  case $2 in FAIL) nfail=$((nfail + 1)); nrun=$((nrun + 1));; PASS) nrun=$((nrun + 1));; SKIP) nskip=$((nskip + 1));; esac   # INFO: a measure, not counted
}
# check NAME TIMEOUT BAD_PATTERN CMD...   FAIL on a non-zero exit, or when the last line matches BAD_PATTERN
check() {
  local name=$1 to=$2 bad=$3; shift 3
  local log=$LOGS/$name.log
  timeout "$to" "$@" > "$log" 2>&1
  local rc=$? last
  last=$(grep -v '^[[:space:]]*$' "$log" | tail -1)
  local st=PASS
  [ $rc -ne 0 ] && st=FAIL
  [ -n "$bad" ] && printf '%s' "$last" | grep -Eq "$bad" && st=FAIL
  [ $rc -eq 124 ] && last="timed out after ${to}s"
  record "$name" "$st" "$last"
  if [ $st = FAIL ]; then
    { echo "### $name"; echo; echo '```'
      grep -E '^(FAIL|ERROR|error|DOUBLE|  +[0-9]+ +MISSING)|EXCEPTION|\(NameError\)|\(NoMethodError\)|Traceback' "$log" | sed "s|$ROOT/||g" | cut -c1-260 | head -20
      echo "$last" | sed "s|$ROOT/||g" | cut -c1-260; echo '```'; echo; } >> "$FAILS"
  fi
}

echo "== static checks"
bad=0; n=0
for f in plugins/*/*.rb mapgen/ruby/*.rb tools/harness/*.rb; do
  n=$((n + 1)); ruby -c "$f" > /dev/null 2>> "$LOGS/ruby_syntax.log" || bad=$((bad + 1))
done
record ruby_syntax "$([ $bad = 0 ] && echo PASS || echo FAIL)" "$n Ruby files, $bad with a syntax error"
NONZERO='(^|[^0-9])[1-9][0-9]* (error|errors|error\(s\)|failed|missing)'
check base_sync_current      120 "not current" "$PY" -I tools/gen_base_sync.py --check
check pokemon_by_badge       300 "out of date" "$PY" -I tools/availability/by_badge.py --check
check errand_asks            120 "^ASKS TOO EARLY" "$PY" -I tools/content/plan_errands.py --check
check quest_fights           120 ' [1-9][0-9]* (under|boards)' "$PY" -I tools/audit/quest_fights.py
check item_curve             120 ' [1-9][0-9]* off the curve' "$PY" -I tools/audit/item_curve.py
check hub_spots              300 "OUT OF DATE" "$PY" -I tools/audit/hub_spots.py --check
check map_shape              300 "SLIPPED"     "$PY" -I tools/audit/map_shape.py --check
check still_water            300 "MISSING"     "$PY" -I tools/audit/still_water.py --check
check hand_maps              300 "not the one"  "$PY" -I tools/audit/hand_maps.py
check map_habits             300 "BELOW THE STANDARD" "$PY" -I tools/audit/map_habits.py --check
check map_life               300 "OUT OF DATE" "$PY" -I tools/audit/map_life.py --check
check back_button            120 ""         "$PY" -I tools/audit/back_button.py --check
check quorum_teams           120 "OUT OF DATE" "$PY" -I tools/content/quorum_teams.py --check
check postgame_trainers      120 "OUT OF DATE" "$PY" -I tools/content/postgame_trainers.py --check
check ruin_rivals           120 "OUT OF DATE" "$PY" -I tools/content/ruin_rivals.py --check
check early_faces_teams      120 "differs"     "$PY" -I tools/content/early_faces.py --check
check festival_web_teams     120 "differs"     "$PY" -I tools/content/festival_web.py --check
check extra_rooms            300 "[1-9][0-9]* failure" "$PY" -I tools/audit/extra_rooms.py
check road_rooms             300 "[1-9][0-9]* failure" "$PY" -I tools/audit/road_rooms.py
# every hand-drawn map walked from every door and edge, and across to its neighbours, against the game before they were drawn (what is meant to differ: mapgen/data/ways_ok.txt)
check map_ways               900 "^map_ways: FAIL" "$PY" -I tools/audit/map_ways.py
check map_strips             900 "^map_strips: FAIL" "$PY" -I tools/audit/map_strips.py                 # the squares that start a scene still reach from wall to wall
check built_tables           60 "^built_tables: FAIL" "$PY" -I tools/audit/built_tables.py            # names, tints and fogs in the built tables are the specs', and every place has its plate
check real_chars             60 "^real_chars: FAIL" "$PY" -I tools/art/real_chars.py --check              # the levers, lamps and tablets of the puzzles are what is on the artists' sheets
# side content per chapter against Reborn / Rejuvenation (design/CONTENT_BY_CHAPTER.md): never below what we had
check optional_areas         300 "[1-9][0-9]* failure" "$PY" -I tools/audit/optional_areas.py
check content_by_chapter     900 "^BELOW BASELINE" env PRISM_RUN_DIR="$RUN_DIR" "$PY" -I tools/audit/content_by_chapter.py --check
check endings_reach          60 "^endings_reach: FAIL" "$PY" -I tools/audit/endings_reach.py --check
# v8 on one page (design/V8_SPEC.md): endings and names, post-game, gates, fields; what it calls built has to be in the code and on the compiled maps; so do our other pages
check v8_spec                60 "^v8_spec: FAIL" "$PY" -I tools/audit/v8_spec.py --check
# a spoken line is 95 characters at most (PF-56): the old long ones are on a list that may only get shorter
# the two places a friend can say who you are becoming still fit their scenes (PF-50)
check drift_hooks            60 "FAIL|not 1" "$PY" -I mapgen/layouts/story_zzz_drift.py --selftest
check drift_built            60 "FAIL" "$PY" -I mapgen/layouts/story_zzz_drift.py --built
# Lake Sallow and Prism Falls (PF-77): after a redraw, can their people still walk where they walk, and is the trigger still the only way through?
check sighting_squares       60 "FAIL" "$PY" -I mapgen/layouts/story_zzz_sightings.py --squares
check story_by_chapter       60 "^BELOW BASELINE" "$PY" -I tools/audit/story_by_chapter.py --check
check line_length            60 "^line_length: FAIL" "$PY" -I tools/audit/line_length.py --check
check credits_roll           30 "FAIL|OUT OF DATE" "$PY" -I tools/gen_credits_roll.py --check
check key_hints              30 "FAIL" "$PY" -I tools/audit/key_hints.py
check hard_roles             60 "FAIL" "$PY" -I tools/audit/hard_roles.py --check
# the shared board (docs/kanban, Gemini, REVIEW 63): board.json is well formed and its two generated views are current
check kanban_board           60 "" "$PY" -I docs/kanban/kanban.py check
# boss fights per chapter against Rejuvenation's (design/benchmarks/boss_fights.json): never fewer than we had
check boss_count             900 "^BELOW BASELINE" env PRISM_RUN_DIR="$RUN_DIR" ruby tools/audit/boss_count.rb --check
check break_hunt             300 "(^|[^0-9])[1-9][0-9]* finding" "$PY" -I tools/audit/break_hunt.py
# every door as a pair: a way back, set down by the door you used, and somewhere to stand (design/DOORS.md)
check doors                  300 ""         "$PY" -I tools/audit/doors.py --kind stuck noback mismatch --strict
check reboot_moves           300 ""         "$PY" -I tools/audit/reboot_moves.py --strict
check reboot_retire          300 ""         "$PY" -I tools/audit/reboot_retire.py --check --quiet
check banned_words          60  ""         "$PY" -I tools/audit/banned_words.py
check road_trainers         60  ""         "$PY" -I tools/audit/road_trainers.py
check validate_trainers      120 "$NONZERO" "$PY" -I tools/validate_trainers.py
check casual_counts          60 "[1-9][0-9]* short" "$PY" -I tools/audit/casual_counts.py
check validate_fields        120 "$NONZERO" ruby tools/validate_fields.rb
check validate_encounters    120 "$NONZERO" "$PY" -I tools/validate_encounters.py
check validate_map_trainers  120 "$NONZERO" "$PY" -I tools/validate_map_trainers.py
check validate_badge_tiers   120 "$NONZERO" "$PY" -I tools/validate_badge_tiers.py
check check_map_events       240 ""         "$PY" -I tools/check_map_events.py
check check_wild_gates       240 '^[1-9]'   "$PY" -I tools/check_wild_gates.py
check check_art_wiring       120 "$NONZERO" "$PY" -I tools/check_art_wiring.py
check check_script_trainers  120 "$NONZERO" "$PY" -I tools/check_script_trainers.py --all --quiet
check check_duplicate_cast   120 '^[1-9][0-9]* double' "$PY" -I tools/check_duplicate_cast.py
check mainquest_selftest     120 '[1-9][0-9]* failed' ruby tools/harness/mainquest/selftest.rb
# a measure, not a check: how much of the chapter scripts' dialogue the game holds
record script_lines_in_game INFO "$(timeout 240 "$PY" -I tools/script_sync.py 2>/dev/null | tail -1)"

if [ $STATIC = 0 ]; then
  echo "== headless suites ($RUN_DIR)"
  SUITES="base_sync all break_guards bag_cap shedinja walls boss_ai mega kestrel_k5 ruin_route ruin_rules tipping_point who_you_become nameplate roads new_story_reach new_story_text festival_web every_scene drowned_faces gift_costs ruin_patrols ruin_returns seventeen_plates altar_floor finale_bosses boss_ko boss_moments warden_sigils boss_wave familiar_faces early_faces bob cap_lock dojo_mentor sakuga velmora_forms relics prism_arena starlight chess_board deep_earth streets glitch mirror_arena eclipse_finalis swamp field_combos field_trainers glass_dunes war_legends weather_cells story_hooks trials beauty_contest glass_horizon spire pavilion items move_hints battle_info map_life map_edges breath side_caves place_plates box_looks trainers"
  if [ ! -d "$RUN_DIR/Data/Scripts" ] && [ ! -f "$RUN_DIR/Data/Scripts.rxdata" ]; then
    for s in $SUITES; do record "run_$s" SKIP "no engine test folder at $RUN_DIR (set PRISM_RUN_DIR)"; done
  else
    if [ -f "$RUN_DIR/PBS/trainers_prismfall.txt" ]; then
      cp pbs/trainers.txt "$RUN_DIR/PBS/trainers_prismfall.txt"
      cp pbs/trainer_types.txt "$RUN_DIR/PBS/trainer_types_prismfall.txt"
      cp pbs/encounters.txt "$RUN_DIR/PBS/encounters_prismfall.txt"
      cp pbs/items_fields.txt "$RUN_DIR/PBS/items_prismfall.txt"
      for f in encounters_badgetiers.txt items_zpower.txt items_relics.txt moves_zpower.txt trainers_trials.txt \
               pokemon_forms_velmora.txt moves_velmora.txt abilities_velmora.txt ribbons_prismfall.txt; do cp "pbs/$f" "$RUN_DIR/PBS/$f"; done
    fi
    export PRISM_RUN_DIR=$RUN_DIR
    first=1
    for s in $SUITES; do
      # run_mega and run_trials write their own reports under docs/; the others get a scratch folder
      # (run_all's default is docs/battle_captures)
      case $s in mega|trials|kestrel_k5|ruin_route) unset PRISM_OUT;; *) mkdir -p "$LOGS/out/$s"; export PRISM_OUT=$LOGS/out/$s;; esac
      if [ $first = 1 ]; then export PRISM_COMPILE=1; else unset PRISM_COMPILE; fi
      first=0
      check "run_$s" 2400 '([1-9][0-9]* failed|[1-9][0-9]* errors?\b|errors: [1-9])' ruby "tools/harness/run_$s.rb"
    done
    unset PRISM_OUT PRISM_COMPILE
    # the items, TMs and rings the game hands out by chapter (the win-rate harness's kit, tools/harness/kit.rb)
    check road_kit 600 "OUT OF DATE" ruby tools/audit/road_kit.rb --check
    BASE_LINE=$(grep -h -m1 '^\[harness\] base project:' "$LOGS/run_base_sync.log" 2>/dev/null | sed 's/^\[harness\] base project: //; s/ in .*//')
    case "$BASE_LINE" in "option A"*) ;; *) BASE_LINE="${BASE_LINE:-unknown} - NOT the playable base, the numbers below are not the game's";; esac
    # "75/79 checks passed" style summaries: fail when the two numbers differ
    awk -F'\t' '{ if (match($3, /[0-9]+\/[0-9]+ checks passed/)) { split(substr($3, RSTART, RLENGTH), a, /[\/ ]/); if (a[1] != a[2] && $2 == "PASS") print $1 } }' "$ROWS" > "$LOGS/short.txt"
    while read -r name; do
      [ -z "$name" ] && continue
      sed -i "s/^$name\tPASS\t/$name\tFAIL\t/" "$ROWS"; nfail=$((nfail + 1))
      { echo "### $name"; echo; echo '```'; grep -E '^FAIL' "$LOGS/$name.log" | cut -c1-260 | head -12; echo '```'; echo; } >> "$FAILS"
    done < "$LOGS/short.txt"
  fi
fi

if [ $SYNC = 1 ]; then
  echo "== layers, specs and built maps"
  check build_sync 1800 '^OUT OF SYNC' bash tools/check_build_sync.sh
fi

echo
echo "$nrun checks run, $nfail failed, $nskip skipped. Logs: $LOGS"
if [ $WRITE = 1 ]; then
  REP=docs/CHECKS_REPORT.md
  {
    echo "# Checks report"
    echo
    echo "> **Generated by \`bash tools/run_checks.sh\`. Do not edit: run the script and commit what it writes.**"
    echo ">"
    echo "> $(date '+%Y-%m-%d %H:%M %Z'), commit \`$(git rev-parse --short HEAD)\`$([ "$dirty" != 0 ] && echo " plus $dirty uncommitted file(s) under plugins, pbs, mapgen or maps_out")."
    echo
    if [ $nfail = 0 ]; then echo "**Result: all $nrun checks pass$([ $nskip != 0 ] && echo " ($nskip skipped)").**"
    else echo "**Result: $nfail of $nrun checks FAIL$([ $nskip != 0 ] && echo " ($nskip skipped)").**"; fi
    echo
    [ -n "$BASE_LINE" ] && { echo "Headless suites ran on: **$BASE_LINE** (\`$RUN_DIR\`)."; echo; }
    echo "| Check | Result | Last line it printed |"
    echo "| :--- | :-: | :--- |"
    awk -F'\t' '{ r = $2; if (r == "FAIL") r = "**FAIL**"; printf "| `%s` | %s | %s |\n", $1, r, $3 }' "$ROWS"
    echo
    if [ -s "$FAILS" ]; then echo "## What failed"; echo; cat "$FAILS"; fi
    echo "## What this does not cover"
    echo
    echo "- Whether a chapter can be played: that takes a real-engine walk (\`tools/harness/visual/chNN/\`)."
    echo "- The battle scene itself: \`tools/harness/visual/battlecheck/\` runs 23 battles in mkxp-z with Elite Battle: DX."
    [ $SYNC = 0 ] && echo "- Layers, specs and built maps agreeing: \`bash tools/check_build_sync.sh\`, or this script with \`--sync\`."
    [ $STATIC = 1 ] && echo "- The headless suites: this run was \`--static\`."
    echo
  } > "$REP"
  echo "wrote $REP"
fi
[ $nfail = 0 ]
