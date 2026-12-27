#!/usr/bin/env bash
#===============================================================================
# Pokémon Prismfall — Standalone Click-and-Play Release Bundler
#
# Assembles a pre-compiled, ready-to-play standalone folder and zip archive
# combining the Essentials v21.1 + EBDX + Gen 9 Pack base runtime with the
# packaged Prismfall DevKit (`dist/Prismfall_DevKit`), pre-installing all
# 495 Prismfall maps / tilesets / switches and pre-compiling PBS, Plugins,
# and EBDX caches inside `mkxp-z` with ZERO dev/test plugins.
#
# Usage:
#   bash tools/build_standalone.sh [VERSION_TAG]
#
# Environment overrides:
#   BASE_DIR     Base Essentials v21.1 + EBDX + Gen 9 Pack project
#                (default: /home/antigravity/pf_engine_run/base)
#   ENGINE_BIN   Linux mkxp-z binary to bundle alongside Windows Game.exe
#                (default: /home/antigravity/pf_engine_run/game/mkxp-z.x86_64)
#   STAGE_ROOT   Temporary staging parent (default: /tmp/prismfall_standalone)
#   SKIP_PACKAGE Set to 1 to skip running tools/package.sh first
#===============================================================================
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VERSION="${1:-RC1}"
BASE_DIR="${BASE_DIR:-/home/antigravity/pf_engine_run/base}"
ENGINE_BIN="${ENGINE_BIN:-/home/antigravity/pf_engine_run/game/mkxp-z.x86_64}"
STAGE_ROOT="${STAGE_ROOT:-/tmp/prismfall_standalone}"
APP_NAME="Pokemon_Prismfall_${VERSION}"
STAGE="${STAGE_ROOT}/${APP_NAME}"
OUT_ZIP="${ROOT}/dist/${APP_NAME}_Standalone.zip"

if [ ! -d "$BASE_DIR" ]; then
  echo "ERROR: BASE_DIR not found: $BASE_DIR" >&2
  exit 1
fi

if [ "${SKIP_PACKAGE:-0}" != "1" ]; then
  echo "==> [1/6] Running tools/package.sh..."
  bash "$ROOT/tools/package.sh"
fi

echo "==> [2/6] Staging pristine standalone tree at $STAGE..."
rm -rf "$STAGE"
mkdir -p "$STAGE"

# Copy base runtime excluding RPG Maker XP editor / dev utilities
rsync -a \
  --exclude='Game.rxproj' \
  --exclude='animmaker.exe' \
  --exclude='animmaker.txt' \
  --exclude='extendtext.exe' \
  --exclude='extendtext.txt' \
  --exclude='townmapgen.html' \
  --exclude='Essentials Docs Wiki.url' \
  --exclude='Data/PluginScripts.rxdata' \
  --exclude='Data/EBDX' \
  --exclude='Plugins/ZZ*' \
  --exclude='Plugins/*Playtest*' \
  --exclude='Plugins/*Demo*' \
  "$BASE_DIR/" "$STAGE/"

# Bundle Linux mkxp-z binary alongside Windows Game.exe (if available)
if [ -f "$ENGINE_BIN" ]; then
  cp -f "$ENGINE_BIN" "$STAGE/mkxp-z.x86_64"
  chmod +x "$STAGE/mkxp-z.x86_64"
fi

echo "==> [3/6] Overlaying packaged Prismfall_DevKit (Plugins, PBS, Data, Graphics, Audio, Fonts)..."
for sub in Plugins PBS Data Graphics Audio Fonts; do
  if [ -d "$ROOT/dist/Prismfall_DevKit/$sub" ]; then
    rsync -a "$ROOT/dist/Prismfall_DevKit/$sub/" "$STAGE/$sub/"
  fi
done

# Ensure zero dev/playtest plugins exist in the shipped standalone tree
rm -rf "$STAGE"/Plugins/ZZ* "$STAGE"/Plugins/*Playtest* "$STAGE"/Plugins/*Demo*

# Configure Game.ini & clean cross-platform mkxp.json for Pokémon Prismfall
cat << 'EOF' > "$STAGE/Game.ini"
[Game]
Library=RGSS104E.dll
Scripts=Data\Scripts.rxdata
Title=Pokemon Prismfall
RTP1=
RTP2=
RTP3=
EOF

write_mkxp_json() {
  local with_linux_ruby="$1"
  /usr/bin/python3 - "$BASE_DIR/mkxp.json" "$STAGE/mkxp.json" "$with_linux_ruby" << 'PY'
import re, sys
src, dst, linux_rb = sys.argv[1], sys.argv[2], sys.argv[3] == "1"
s = open(src, encoding="utf-8").read().replace("\r\n", "\n")
s = re.sub(r'"windowTitle"\s*:\s*"[^"]*"', '"windowTitle": "Pokémon Prismfall"', s)
s = re.sub(r'//\s*"dataPathApp"\s*:\s*"[^"]*"', '"dataPathApp": "Pokemon Prismfall"', s)
s = re.sub(r'//\s*"dataPathOrg"\s*:\s*"[^"]*"', '"dataPathOrg": "Prismfall"', s)
if linux_rb:
    s = s.replace('"windowTitle": "Pokémon Prismfall",',
                  '"rubyLoadpath": ["/usr/lib/x86_64-linux-gnu/ruby/3.2.0", "/usr/lib/ruby/3.2.0"],\n    "windowTitle": "Pokémon Prismfall",', 1)
    s = re.sub(r'"vsync"\s*:\s*true', '"vsync": false', s)
open(dst, "w", encoding="utf-8").write(s)
PY
}

# Include player-facing docs & Linux launcher
cp -f "$ROOT/README.md" "$STAGE/README.md"
cp -f "$ROOT/docs/CREDITS.md" "$STAGE/CREDITS.md"
cp -f "$ROOT/design/WALKTHROUGH.md" "$STAGE/WALKTHROUGH.md"

cat << 'EOF' > "$STAGE/play_linux.sh"
#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "$HERE"
exec ./mkxp-z.x86_64 "$@"
EOF
chmod +x "$STAGE/play_linux.sh"

cat << 'EOF' > "$STAGE/HOW_TO_PLAY.txt"
===============================================================================
  POKEMON PRISMFALL — STANDALONE RELEASE
===============================================================================

Windows:
  Double-click Game.exe to play!
  (All 495 maps, tilesets, switches, PBS data, plugins, and EBDX caches are
   already installed and pre-compiled — just click New Game!)

Linux (x86_64):
  Run ./play_linux.sh (or ./mkxp-z.x86_64) from this folder.

Controls (customizable via F1):
  Arrow Keys        : Move
  Z / Space / Enter : Confirm / Interact
  X / Esc           : Cancel / Menu
  Shift             : Run (or toggle Auto-Run in Options)
  F8                : Screenshot
  Alt+Enter         : Fullscreen

Included docs:
  - README.md       : Overview & feature summary
  - CREDITS.md      : Full engine, plugin, art, and CC0 audio attributions
  - WALKTHROUGH.md  : Complete chapter-by-chapter guide (Prologue - Postgame + Ruin)
===============================================================================
EOF

echo "==> [4/6] Pre-installing maps/tilesets/switches & pre-compiling Data/*.dat + EBDX in real mkxp-z..."
if [ -x "$STAGE/mkxp-z.x86_64" ] && command -v xvfb-run >/dev/null 2>&1; then
  # Temporarily inject Linux Ruby loadpath so mkxp-z loads zlib cleanly on Ubuntu
  write_mkxp_json 1

  # Temporary 1-shot compile-and-install helper (removed before final clean PluginScripts pass!)
  mkdir -p "$STAGE/Plugins/ZZ_CompileExit"
  cat << 'EOF' > "$STAGE/Plugins/ZZ_CompileExit/meta.txt"
Name         = ZZ Compile Exit
Version      = 1.0.0
Essentials   = 21.1
EOF
  cat << 'EOF' > "$STAGE/Plugins/ZZ_CompileExit/001_Exit.rb"
if ENV["PF_STANDALONE_COMPILE_ONLY"] == "1"
  TRACE_LOG = "/tmp/pf_standalone_compile.trace"
  def pf_trace(line)
    File.open(TRACE_LOG, "a") { |f| f.puts(line) }
  end
  # Override top-level Object#pbMessage / pbConfirmMessage (NOT module Kernel, which Object shadows!)
  def pbMessage(msg, *_a)
    pf_trace("[COMPILE MSG] #{msg.to_s.gsub(/\s+/, ' ')}")
    return 0
  end
  def pbConfirmMessage(msg, *_a)
    pf_trace("[COMPILE CONFIRM] #{msg.to_s.gsub(/\s+/, ' ')}")
    return true
  end
  # Pre-install Tilesets/System/MapInfos right before Compiler.main (after all plugins load, before import_new_maps!)
  if defined?(Compiler) && Compiler.respond_to?(:main)
    class << Compiler
      alias pf_standalone_orig_main main
      def main
        if defined?(PrismfallMapInstaller)
          ts = PrismfallMapInstaller.install_tilesets
          sy = PrismfallMapInstaller.install_system
          mi = PrismfallMapInstaller.install_mapinfos
          pf_trace("[STANDALONE MAP INSTALL OK] tilesets=#{ts ? ts[0].length : 0}+#{ts ? ts[1].length : 0} system=#{sy.inspect} mapinfos=#{mi.inspect}")
        end
        pf_standalone_orig_main
      end
    end
  end
  if defined?(pbCallTitle)
    alias pf_standalone_orig_pbCallTitle pbCallTitle
    def pbCallTitle
      pf_trace("[STANDALONE COMPILE OK] plugins=#{PluginManager.plugins.size} trainers=#{GameData::Trainer.count} maps=#{Dir.glob('Data/Map[0-9][0-9][0-9].rxdata').size}")
      Kernel.exit!(0)
    end
  end
end
EOF

  rm -f /tmp/pf_standalone_compile.trace \
        "$STAGE/Data/PluginScripts.rxdata" "$STAGE/Data/trainers.dat" "$STAGE/Data/encounters.dat" \
        "$STAGE/Data/items.dat" "$STAGE/Data/moves.dat" "$STAGE/Data/trainer_types.dat" \
        "$STAGE/Data/map_metadata.dat" "$STAGE/Data/map_connections.dat" "$STAGE/Data/town_map.dat" \
        "$STAGE"/Data/*.ebdx
  (cd "$STAGE" && ALSOFT_DRIVERS=null PF_STANDALONE_COMPILE_ONLY=1 timeout 120 xvfb-run -a -s "-screen 0 640x480x24" ./mkxp-z.x86_64 debug > /tmp/pf_standalone_compile.log 2>&1)
  cat /tmp/pf_standalone_compile.trace 2>/dev/null || true
  if ! grep -q '^\[STANDALONE COMPILE OK\]' /tmp/pf_standalone_compile.trace 2>/dev/null; then
    echo "ERROR: Pass 1 pre-compile did not complete cleanly! See /tmp/pf_standalone_compile.log" >&2
    tail -n 30 /tmp/pf_standalone_compile.log >&2
    exit 1
  fi

  # Remove temp compile helper & .prismfall-bak backups, then rebuild a pristine PluginScripts.rxdata with 0 dev plugins!
  rm -rf "$STAGE/Plugins/ZZ_CompileExit" "$STAGE/Data/PluginScripts.rxdata" "$STAGE"/Data/*.prismfall-bak
  (
    cd "$STAGE"
    ALSOFT_DRIVERS=null xvfb-run -a -s "-screen 0 640x480x24" ./mkxp-z.x86_64 debug > /tmp/pf_standalone_cleanboot.log 2>&1 &
    PID=$!
    LAST_SZ=-1
    STABLE=0
    for _ in $(seq 1 60); do
      if [ -f "$STAGE/Data/PluginScripts.rxdata" ]; then
        CUR_SZ=$(stat -c%s "$STAGE/Data/PluginScripts.rxdata" 2>/dev/null || echo 0)
        if [ "$CUR_SZ" -gt 100000 ] && [ "$CUR_SZ" = "$LAST_SZ" ]; then
          STABLE=$((STABLE + 1))
          if [ "$STABLE" -ge 3 ]; then
            break
          fi
        else
          STABLE=0
        fi
        LAST_SZ="$CUR_SZ"
      fi
      sleep 1
    done
    kill "$PID" 2>/dev/null || true
    pkill -P "$PID" 2>/dev/null || true
    wait "$PID" 2>/dev/null || true
  )

  # Restore clean cross-platform mkxp.json for shipping (Windows + Linux)
  write_mkxp_json 0
  echo "Clean pre-compiled boot succeeded (0 dev plugins, all 495 maps & EBDX ready)!"
else
  write_mkxp_json 0
  echo "WARNING: mkxp-z or xvfb-run unavailable; skipping pre-compilation step."
fi

echo "==> [5/6] Verifying standalone bundle integrity..."
for req in Game.exe RGSS104E.dll x64-msvcrt-ruby310.dll zlib1.dll soundfont.sf2 Game.ini mkxp.json Data/PluginScripts.rxdata Data/trainers.dat Data/encounters.dat Data/items.dat Data/moves.dat Data/pokemon.ebdx Data/animationmap.ebdx Data/Tilesets.rxdata Data/MapInfos.rxdata Data/System.rxdata Data/Map100.rxdata Data/Map111.rxdata Data/Map963.rxdata; do
  if [ ! -f "$STAGE/$req" ]; then
    echo "ERROR: Missing required file in standalone bundle: $req" >&2
    exit 1
  fi
done
DEV_PLUGINS=$(find "$STAGE/Plugins" -maxdepth 1 \( -name 'ZZ*' -o -name '*Playtest*' -o -name '*Demo*' \) | wc -l)
if [ "$DEV_PLUGINS" -ne 0 ]; then
  echo "ERROR: Found $DEV_PLUGINS dev plugin(s) in standalone bundle!" >&2
  exit 1
fi
ruby -e '
  data = Marshal.load(File.binread(ARGV[0]))
  names = data.map { |entry| entry[0].to_s }
  bad = names.select { |n| n =~ /\AZZ[\s_]|Compile Exit|Demo Autorun|Playtest/i }
  raise "Dev plugin leaked into PluginScripts.rxdata: #{bad.inspect}" unless bad.empty?
  raise "Expected >= 16 compiled plugins, got #{names.size}: #{names.inspect}" if names.size < 16
  puts "PluginScripts.rxdata verified: #{names.size} clean plugins (#{names.join(", ")})"
' "$STAGE/Data/PluginScripts.rxdata"
MAP_CNT=$(ls "$STAGE"/Data/Map[0-9][0-9][0-9].rxdata | wc -l)
PLUG_CNT=$(find "$STAGE/Plugins" -maxdepth 1 -mindepth 1 -type d | wc -l)
EBDX_CNT=$(ls "$STAGE"/Data/*.ebdx | wc -l)
echo "Verified: $MAP_CNT maps, $PLUG_CNT clean plugins, $EBDX_CNT EBDX caches, Windows Game.exe + Linux mkxp-z.x86_64, pre-installed Tilesets/MapInfos/System, pre-compiled Data/*.dat & PluginScripts.rxdata!"

echo "==> [6/6] Packaging $OUT_ZIP..."
rm -f "$OUT_ZIP"
(cd "$STAGE_ROOT" && zip -q -r "$OUT_ZIP" "$APP_NAME")
ls -lh "$OUT_ZIP"
echo "Built standalone release bundle: $OUT_ZIP"
