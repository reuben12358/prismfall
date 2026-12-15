#!/bin/bash
#===============================================================================
# The chapter chain, one walker after another, each from the real save the one before it wrote
# (/home/claude/prismfall_chain/chN_end.rxdata); stops at the first walker that does not write its end save.
#   bash tools/harness/visual/run_chain.sh [first] [last]      chapters 6..17 (default all); Act I (ch0_5) first:
#   RUN_TIMEOUT=7000 bash tools/harness/visual/intro/run_intro.sh --capture $PWD/tools/harness/visual/ch0_5/010_Act1Walk.rb --plan act1walk
# Before: python3 -I mapgen/export_tilesets_rxdata.py; cp maps_out/Data/Map*.rxdata maps_out/Data/system_prismfall.txt
#   maps_out/Data/mapinfos_prismfall.txt /home/claude/run_intro/game/Data/ (and the PBS files tools/run_checks.sh copies).
# Logs: /home/claude/prismfall_chain/logs/chain_driver.txt (one line per walker) and chN_demo.log / chN_stdout.txt.
# Walker options pass through the environment (e.g. CH15_RESUME=1). Keep each call under two hours of walking.
#===============================================================================
cd /home/claude/prismfall || exit 1
LOG=/home/claude/prismfall_chain/logs
DEMO=/home/claude/run_intro/game/Captures/demo.log
first=${1:-6}; last=${2:-17}
while read -r ch file plan end tmo; do
  [ "$ch" -lt "$first" ] && continue; [ "$ch" -gt "$last" ] && break
  echo "$(date +%T) ch$ch start ($plan)" >> $LOG/chain_driver.txt
  rm -f "$DEMO"
  RUN_TIMEOUT=$tmo timeout $((tmo + 120)) bash tools/harness/visual/intro/run_intro.sh --capture "$PWD/tools/harness/visual/ch$ch/$file" --plan "$plan" > $LOG/ch${ch}_stdout.txt 2>&1
  cp "$DEMO" $LOG/ch${ch}_demo.log 2>/dev/null
  if [ "$end" = "-" ]; then
    echo "$(date +%T) ch$ch finished (no end save expected)" >> $LOG/chain_driver.txt
  elif grep -q "RESULT chain saved .*/$end.rxdata" "$DEMO" 2>/dev/null; then
    echo "$(date +%T) ch$ch OK -> $end" >> $LOG/chain_driver.txt
  else
    echo "$(date +%T) ch$ch STOPPED (no $end)" >> $LOG/chain_driver.txt
    exit 1
  fi
done <<'LIST'
6 010_Ch6StoryCapture.rb ch6story ch6_end 5400
7 010_Ch7StoryCapture.rb ch7story ch7_end 5400
8 008_Ch8StoryCapture.rb ch8story ch8_end 5400
9 010_Ch9StoryCapture.rb ch9story ch9_end 5400
10 010_Ch10StoryCapture.rb ch10story ch10_end 5400
11 010_Ch11StoryCapture.rb rimeholt11 ch11_end 5400
12 010_Ch12StoryCapture.rb ch12story ch12_end 5400
13 010_Ch13StoryCapture.rb ch13story ch13_end 5400
14 010_Ch14StoryCapture.rb ch14story ch14_end 3600
15 010_Ch15StoryCapture.rb ch15story ch15_end 3600
16 010_Ch16StoryCapture.rb ch16story ch16_end 2400
17 010_Ch17StoryCapture.rb ch17story - 2400
LIST
echo "$(date +%T) chain finished" >> $LOG/chain_driver.txt
