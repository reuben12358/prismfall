# Performance: what the engine spends its time on (Claude, 2026-12-22)

Reuben: "continue working on other optimizations". Measured in the real engine with the three tools in
`tools/harness/visual/perf/`:

| Tool | Measures |
|---|---|
| `010_MapPerf.rb` | each map's walk-in time and what one frame costs; `PERF_LOAD=1` splits the walk-in |
| `020_SliceCheck.rb` | the same maps drawn with tile slices and with whole sheets, compared pixel by pixel |
| `030_ScreenPerf.rb` | battles and menus: time to open, the longest freeze, the slowest pictures |

## What was slow: walking onto a map

Our biggest tileset is 114,240 pixels tall, 117 MB in memory. The engine read all of it on every map change, then once
more for every different tile an event wears. A map uses about a hundred of its 25,000 tiles.

The build now cuts the four biggest sheets and six others into slices of 64 tiles, and Core 077 loads the slices a map
needs (usually about 15 of 446).

| Map | Before | After |
|---|---|---|
| Map 232 (a gym's puzzle room) | 3.8 s | 0.12 s |
| Map 191 (a gym's puzzle room) | 3.2 s | 0.13 s |
| 211, the same | 1.9 s | 0.17 s |
| 552, a road with a puzzle | 1.9 s | 0.32 s |
| 524 Gossamer Wood | 1.7 s | 0.21 s |
| 100 Ferrow's Landing | 1.1 s | 0.39 s |
| 140 Saltmere | 0.9 s | 0.34 s |

The tiles take 4 to 23 MB a map now. 58 maps draw the same picture both ways.

**For anybody building the game:** `tools/overlay_reskin.py` cuts the slices at the end of every build, so `package.sh`,
the standalone build and the captures all have them. A build made another way needs
`python3 -I tools/tileset_slices.py <game>/Graphics` after the sheets are in place, and has to ship
`Graphics/Tilesets/slices/`. Without the slices, or with a sheet changed since, the game uses the whole sheet as before.

## What was already fine

- **A frame** costs 1 to 3.5 ms of the 16.7 it has, on every one of the 58 biggest maps. All our every-frame hooks
  together take 0.01 ms.
- **A quest step or a switch** re-checks every event on the map in 1 to 7 ms.
- **Battles:** no freeze over 0.3 s. The 9 seconds before a wild battle's first menu are its animation (W speeds it up).
- **Menus** open without a freeze over 0.41 s (the summary).
