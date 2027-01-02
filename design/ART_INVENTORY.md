# What on the sheet is real art, and what code made

Written by `python3 -I tools/art/art_inventory.py` at `73289e16`; run it again after maps change. The table for tools is `mapgen/data/art_inventory.json`, the pictures are in `docs/art_inventory/`.

It counts the **PF Rejuv** sheet, which 576 drawn maps use (239 of them drawn by hand). Maps on other sheets are not counted piece by piece: Prismfall Interior (44554 squares), PF Rejuv Halls (8664 squares).

## The numbers

- 1949 named pieces and sets. **1690 are code-made**, 1505 of those stand on a map, and 575 of the 576 maps have at least one.
- 101 more are plates pasted in on 2026-12-02 (`art/tileset_plates/`). No script in the repo draws them, so the repo cannot say whether a model or a script made them. Gemini knows.
- 206 of the code-made pieces that are on a map have at least one real drawing of the right size already in our hands (see Stand-ins).

Share of placed squares (a square is one tile on one layer of one map; autotiles are the water, paths and shores):

| What | Tiles on the sheet | Squares, all maps | Share | Squares, hand-drawn | Share |
|---|---:|---:|---:|---:|---:|
| Real art, as it came | 70 | 1720 | 0.1% | 126 | 0.0% |
| Real art, recoloured by the whole-sheet regrade | 12714 | 533346 | 22.9% | 512646 | 26.8% |
| Real art ported from tileset 33, recoloured by the regrade | 727 | 13449 | 0.6% | 11923 | 0.6% |
| Plates from 2026-12-02 (art/tileset_plates) | 1781 | 29053 | 1.2% | 24642 | 1.3% |
| Houses painted by tools/art/houses | 4037 | 26867 | 1.2% | 26721 | 1.4% |
| Ground shadows | 85 | 0 | 0.0% | 0 | 0.0% |
| Kit drawings | 2515 | 701227 | 30.1% | 359507 | 18.8% |
| Kit pieces redrawn since | 265 | 1549 | 0.1% | 1515 | 0.1% |
| Real art recoloured by rcustom.py | 619 | 10728 | 0.5% | 8583 | 0.4% |
| Log houses with recoloured roofs | 509 | 3811 | 0.2% | 3811 | 0.2% |
| Rock, trees and paving recoloured | 395 | 185000 | 7.9% | 156432 | 8.2% |
| Small things from hand_bits.py | 999 | 495396 | 21.2% | 495396 | 25.9% |
| Old house fronts, on no map any more | 2212 | 1194 | 0.1% | 1176 | 0.1% |
| Real tiles whose outline changed | 14 | 527 | 0.0% | 505 | 0.0% |
| Nobody claims it | 244 | 41713 | 1.8% | 41713 | 2.2% |
| Autotiles (see below) | | 223927 | 9.6% | 211420 | 11.1% |

## Is the real art as it came?

The games' own folders are not on this machine, so each part is set against the sheet as `rcompose.py` first pasted it (`de80f2ed:maps_out/Graphics/Tilesets/PF Rejuv.png`).
"Same outline, new colours" is what `mapgen/gen5_reskin.py` did when it went over the whole sheet; "blank then filled" is an empty cell one of our tools has since used.

| Part | Source | Drawn cells | Identical today | Same outline, new colours | Outline changed | Blank then filled |
|---|---|---:|---:|---:|---:|---:|
| `gl` | rejuvenation, Goldenleaf Forrest | 3056 | 4 | 3048 | 4 | 1021 |
| `sh` | rejuvenation, Sheridan_2 | 1392 | 0 | 1387 | 5 | 508 |
| `ak` | rejuvenation, Route 4 | 1074 | 0 | 1074 | 0 | 346 |
| `kf` | rejuvenation, Kristiline Town (Frozen) | 1738 | 0 | 1733 | 5 | 387 |
| `rb4` | reborn, Route4 | 342 | 0 | 342 | 0 | 698 |
| `ap` | rejuvenation, Aevium Past | 5184 | 54 | 5130 | 0 | 851 |
| `pf` | ours | 8262 | 12 | 5751 | 2499 | 2473 |

## Autotiles

| Name | Ours | Against its first copy in git | Squares | Maps |
|---|---|---|---:|---:|
| RJ Dirt |  | changed since its first copy | 52356 | 28 |
| RJ Ocean |  | changed since its first copy | 20885 | 17 |
| RJ DirtDark |  | changed since its first copy | 20837 | 46 |
| RJ Still water |  | changed since its first copy | 18341 | 55 |
| PF Cave Pool | yes | changed since its first copy | 16028 | 166 |
| PF Packed Snow | yes | changed since its first copy | 14772 | 32 |
| RJ Sea deep |  | changed since its first copy | 13919 | 37 |
| RB Still water snow |  | changed since its first copy | 8997 | 20 |
| PF Magma | yes | changed since its first copy | 8333 | 45 |
| RJ Sea(Grass) |  | changed since its first copy | 7139 | 25 |
| PF Frozen Pond | yes | changed since its first copy | 6797 | 19 |
| PF Saltmere Cobbles | yes | changed since its first copy | 6609 | 5 |
| PF Sea Cave | yes | changed since its first copy | 6063 | 29 |
| RJ Sand shore_2 |  | changed since its first copy | 5711 | 10 |
| RJ Sand shore |  | changed since its first copy | 5487 | 6 |
| PF Salt Lake | yes | changed since its first copy | 2258 | 7 |
| PF Gravel Spring | yes | changed since its first copy | 2211 | 10 |
| PF Lock Water | yes | changed since its first copy | 1731 | 6 |
| RJ Waterfall |  | changed since its first copy | 1511 | 58 |
| PF Stream | yes | the same as its first copy | 946 | 2 |
| RJ KristilineWatersFrozen |  | changed since its first copy | 916 | 7 |
| RJ KristilineDirt |  | changed since its first copy | 911 | 2 |
| RJ Waterfall bottom |  | changed since its first copy | 506 | 59 |
| RJ Gravel(G) |  | changed since its first copy | 384 | 5 |
| PF Saltmere Flags | yes | changed since its first copy | 117 | 1 |
| PF Copper | yes | the same as its first copy | 97 | 1 |
| PF Copper Fall | yes | the same as its first copy | 24 | 1 |
| RJ Waterfall crest |  | changed since its first copy | 20 | 8 |
| PF Stream Foot | yes | the same as its first copy | 9 | 1 |
| RJ Waterfall (1) |  | no first copy in git | 6 | 1 |
| PF Stream Fall | yes | the same as its first copy | 6 | 1 |

## The code-made pieces that matter most

Priority 1: on a map by Chapter 3, or on twenty maps or more. 2: by Chapter 8, or on six or more. 3: the rest that are used. 4: on no map, so nothing needs drawing until a map wants it.

| # | Piece | Size | Made by | How | Maps | Hand-drawn | Squares | First chapter | Pri |
|---:|---|---|---|---|---:|---:|---:|---:|---:|
| 1 | `cv_walllamp` | 1x1 | mapgen/cdraw.py | drawn from nothing | 144 | 15 | 539 | 1 | 1 |
| 2 | `E_f1` | 1x1 | mapgen/cdraw.py | drawn from nothing | 127 | 23 | 16528 | 5 | 1 |
| 3 | `E_f0` | 1x1 | mapgen/cdraw.py | drawn from nothing | 127 | 23 | 16488 | 5 | 1 |
| 4 | `E_f3` | 1x1 | mapgen/cdraw.py | drawn from nothing | 127 | 23 | 13651 | 5 | 1 |
| 5 | `E_f2` | 1x1 | mapgen/cdraw.py | drawn from nothing | 127 | 23 | 11691 | 5 | 1 |
| 6 | `L_f1` | 1x1 | mapgen/cdraw.py | drawn from nothing | 123 | 49 | 25515 | 1 | 1 |
| 7 | `L_f0` | 1x1 | mapgen/cdraw.py | drawn from nothing | 120 | 45 | 25238 | 1 | 1 |
| 8 | `L_f3` | 1x1 | mapgen/cdraw.py | drawn from nothing | 119 | 45 | 23901 | 1 | 1 |
| 9 | `L_f2` | 1x1 | mapgen/cdraw.py | drawn from nothing | 119 | 45 | 22839 | 1 | 1 |
| 10 | `nr_col` | 1x2 | mapgen/ndraw.py | drawn from nothing | 113 | 52 | 1199 | 5 | 1 |
| 11 | `cv_tools` | 1x1 | mapgen/cdraw.py | drawn from nothing | 111 | 75 | 157 | 4 | 1 |
| 12 | `E_m0a` | 1x1 | mapgen/cdraw.py | drawn from nothing | 105 | 6 | 6031 | 5 | 1 |
| 13 | `E_m0b` | 1x1 | mapgen/cdraw.py | drawn from nothing | 105 | 6 | 5472 | 5 | 1 |
| 14 | `E_m1a` | 1x1 | mapgen/cdraw.py | drawn from nothing | 105 | 6 | 5456 | 5 | 1 |
| 15 | `E_m1b` | 1x1 | mapgen/cdraw.py | drawn from nothing | 105 | 6 | 5159 | 5 | 1 |
| 16 | `E_m2a` | 1x1 | mapgen/cdraw.py | drawn from nothing | 105 | 6 | 5107 | 5 | 1 |
| 17 | `E_m2b` | 1x1 | mapgen/cdraw.py | drawn from nothing | 105 | 6 | 4952 | 5 | 1 |
| 18 | `wr_sacks` | 1x1 | mapgen/gdraw.py | drawn from nothing | 104 | 84 | 257 | 1 | 1 |
| 19 | `E_m3b` | 1x1 | mapgen/cdraw.py | drawn from nothing | 100 | 7 | 21865 | 5 | 1 |
| 20 | `E_m3a` | 1x1 | mapgen/cdraw.py | drawn from nothing | 99 | 7 | 21568 | 5 | 1 |
| 21 | `L_m1b` | 1x1 | mapgen/cdraw.py | drawn from nothing | 92 | 19 | 4830 | 1 | 1 |
| 22 | `L_m2a` | 1x1 | mapgen/cdraw.py | drawn from nothing | 92 | 20 | 4754 | 1 | 1 |
| 23 | `L_m2b` | 1x1 | mapgen/cdraw.py | drawn from nothing | 92 | 20 | 4396 | 1 | 1 |
| 24 | `L_m1a` | 1x1 | mapgen/cdraw.py | drawn from nothing | 91 | 19 | 5168 | 1 | 1 |
| 25 | `L_m3a` | 1x1 | mapgen/cdraw.py | drawn from nothing | 90 | 26 | 14778 | 1 | 1 |
| 26 | `L_m0a` | 1x1 | mapgen/cdraw.py | drawn from nothing | 89 | 16 | 5636 | 1 | 1 |
| 27 | `L_m0b` | 1x1 | mapgen/cdraw.py | drawn from nothing | 89 | 16 | 4923 | 1 | 1 |
| 28 | `S_f0` | 1x1 | mapgen/cdraw.py | drawn from nothing | 86 | 30 | 23829 | 3 | 1 |
| 29 | `S_f1` | 1x1 | mapgen/cdraw.py | drawn from nothing | 85 | 29 | 39969 | 3 | 1 |
| 30 | `L_m3b` | 1x1 | mapgen/cdraw.py | drawn from nothing | 83 | 18 | 14119 | 1 | 1 |
| 31 | `S_f3` | 1x1 | mapgen/cdraw.py | drawn from nothing | 82 | 27 | 21460 | 3 | 1 |
| 32 | `lm_inlay_h` | 1x1 | mapgen/ldraw.py | drawn from nothing | 82 | 4 | 2264 | 4 | 1 |
| 33 | `Z_shadow` | 1x1 | mapgen/ldraw.py | drawn from nothing | 80 | 1 | 1292 | 4 | 1 |
| 34 | `Y_shadow` | 1x1 | mapgen/ldraw.py | drawn from nothing | 80 | 1 | 1292 | 4 | 1 |
| 35 | `Q_shadow` | 1x1 | mapgen/ldraw.py | drawn from nothing | 80 | 1 | 1292 | 4 | 1 |
| 36 | `E_rock0` | 1x1 | mapgen/cdraw.py | drawn from nothing | 79 | 6 | 168 | 5 | 1 |
| 37 | `pf_roadstone` | 1x2 | mapgen/ndraw.py | drawn from nothing | 78 | 53 | 380 | 1 | 1 |
| 38 | `F_m0a` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 7171 | 5 | 1 |
| 39 | `F_m0b` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 7171 | 5 | 1 |
| 40 | `H_m0a` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 7171 | 5 | 1 |
| 41 | `H_m0b` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 7171 | 5 | 1 |
| 42 | `N_m0a` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 7171 | 5 | 1 |
| 43 | `N_m0b` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 7171 | 5 | 1 |
| 44 | `P_m0a` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 7171 | 5 | 1 |
| 45 | `P_m0b` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 7171 | 5 | 1 |
| 46 | `G_m0a` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 7171 | 5 | 1 |
| 47 | `G_m0b` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 7171 | 5 | 1 |
| 48 | `A_m0a` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 7171 | 5 | 1 |
| 49 | `A_m0b` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 7171 | 5 | 1 |
| 50 | `T_f0` | 1x1 | mapgen/cdraw.py | drawn from nothing | 77 | 4 | 3653 | 8 | 1 |
| 51 | `F_m1a` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 3333 | 5 | 1 |
| 52 | `H_m1a` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 3333 | 5 | 1 |
| 53 | `N_m1a` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 3333 | 5 | 1 |
| 54 | `P_m1a` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 3333 | 5 | 1 |
| 55 | `G_m1a` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 3333 | 5 | 1 |
| 56 | `A_m1a` | 1x1 | mapgen/mdraw.py | drawn from nothing | 77 | 3 | 3333 | 5 | 1 |
| 57 | `T_f1` | 1x1 | mapgen/cdraw.py | drawn from nothing | 77 | 4 | 2595 | 8 | 1 |
| 58 | `F_m1b` | 1x1 | mapgen/mdraw.py | drawn from nothing | 76 | 2 | 3234 | 5 | 1 |
| 59 | `H_m1b` | 1x1 | mapgen/mdraw.py | drawn from nothing | 76 | 2 | 3234 | 5 | 1 |
| 60 | `N_m1b` | 1x1 | mapgen/mdraw.py | drawn from nothing | 76 | 2 | 3234 | 5 | 1 |

By priority: 743 at priority 1, 480 at priority 2, 282 at priority 3, 185 at priority 4. The full list is in the JSON and in the request to Gemini.

## Stand-ins

A real drawing we already hold with the same footprint (and for a building the same door square), or a smaller one whose door lands on the same square. Nothing is installed. Pictures: `docs/art_inventory/standins_*.png`.

| Piece | Size | Door | Maps | Candidates |
|---|---|---|---:|---|
| `cv_shaft` | 2x3 |  | 56 | `fo_fairy_26` (same size, no door); `fo_rustic_04` (same size, no door); `fo_rustic_09` (same size, no door); `hb_shed` (same size, no door); `nt_dpine_sh` (same size, no door) and 20 more |
| `wr_supply` | 2x2 |  | 46 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `x_boulder_basalt` | 2x2 |  | 41 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `nr_ruin` | 3x2 |  | 40 | `fo_fairy_02` (same size, no door); `fo_fairy_04` (same size, no door); `fo_fairy_05` (same size, no door); `fo_fairy_06` (same size, no door); `fo_fairy_31` (same size, no door) and 18 more |
| `cv_pump` | 2x2 |  | 34 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `x_boulder_ice` | 2x2 |  | 32 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `x_dead_char` | 3x3 |  | 31 | `fo_fairy_16` (same size, no door); `hb_wheelhouse` (same size, no door); `hs_jonquil_12` (same size, no door); `hs_pointy_17` (same size, no door); `hs_pointy_18` (same size, no door) and 14 more |
| `cv_frame` | 3x2 |  | 31 | `fo_fairy_02` (same size, no door); `fo_fairy_04` (same size, no door); `fo_fairy_05` (same size, no door); `fo_fairy_06` (same size, no door); `fo_fairy_31` (same size, no door) and 18 more |
| `x_boulder_slate` | 2x2 |  | 30 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `fw_rack` | 2x2 |  | 29 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `x_boulder_grey` | 2x2 |  | 28 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `x_dead_ash` | 3x3 |  | 27 | `fo_fairy_16` (same size, no door); `hb_wheelhouse` (same size, no door); `hs_jonquil_12` (same size, no door); `hs_pointy_17` (same size, no door); `hs_pointy_18` (same size, no door) and 14 more |
| `pf_hayrick` | 2x2 |  | 27 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `x_pine_snow` | 2x3 |  | 25 | `fo_fairy_26` (same size, no door); `fo_rustic_04` (same size, no door); `fo_rustic_09` (same size, no door); `hb_shed` (same size, no door); `nt_dpine_sh` (same size, no door) and 20 more |
| `x_boulder_sandstone` | 2x2 |  | 23 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `wr_bonecart` | 2x2 |  | 23 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `x_tree_snow` | 3x4 |  | 22 | `fo_haunted_06` (same size, no door); `hs_jonquil_32` (same size, no door); `nt_blossom` (same size, no door); `nt_lime` (same size, no door); `nt_olive` (same size, no door) and 14 more |
| `x_dead_bone` | 3x3 |  | 22 | `fo_fairy_16` (same size, no door); `hb_wheelhouse` (same size, no door); `hs_jonquil_12` (same size, no door); `hs_pointy_17` (same size, no door); `hs_pointy_18` (same size, no door) and 14 more |
| `gw_rack` | 3x2 |  | 17 | `fo_fairy_02` (same size, no door); `fo_fairy_04` (same size, no door); `fo_fairy_05` (same size, no door); `fo_fairy_06` (same size, no door); `fo_fairy_31` (same size, no door) and 18 more |
| `wr_tally` | 3x2 |  | 17 | `fo_fairy_02` (same size, no door); `fo_fairy_04` (same size, no door); `fo_fairy_05` (same size, no door); `fo_fairy_06` (same size, no door); `fo_fairy_31` (same size, no door) and 18 more |
| `wh_c` | 6x7 | [2, 6] | 16 | `pf_g_tree4` (same size, same door); `pf_g_tree4p` (same size, door not recorded: look); `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square) |
| `gt_tower` | 3x6 |  | 16 | `hs_jonquil_11` (same size, no door) |
| `th_m` | 5x6 | [2, 5] | 15 | `h_blue` (same size, door not recorded: look); `h_teal` (same size, door not recorded: look); `t_lodge` (same size, door not recorded: look); `t_shop_purple` (same size, door not recorded: look); `t_stall` (same size, door not recorded: look) and 2 more |
| `gw_spool` | 2x2 |  | 15 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `x_tree_dry` | 3x4 |  | 14 | `fo_haunted_06` (same size, no door); `hs_jonquil_32` (same size, no door); `nt_blossom` (same size, no door); `nt_lime` (same size, no door); `nt_olive` (same size, no door) and 14 more |
| `gw_drape0` | 2x3 |  | 14 | `fo_fairy_26` (same size, no door); `fo_rustic_04` (same size, no door); `fo_rustic_09` (same size, no door); `hb_shed` (same size, no door); `nt_dpine_sh` (same size, no door) and 20 more |
| `x_tree_rust` | 3x4 |  | 13 | `fo_haunted_06` (same size, no door); `hs_jonquil_32` (same size, no door); `nt_blossom` (same size, no door); `nt_lime` (same size, no door); `nt_olive` (same size, no door) and 14 more |
| `th_ak` | 3x6 | [1, 5] | 13 | `hs_jonquil_11` (same size, door not recorded: look) |
| `vb_bell` | 4x3 |  | 13 | `t_crate_pair` (same size, no door) |
| `wh_e` | 8x8 | [3, 7] | 12 | `gl_graves` (same size, door not recorded: look); `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square); `pf_g_tree4` (smaller, door on the same square); `sh_cot` (smaller, door on the same square) |
| `th_k` | 4x7 | [1, 6] | 12 | `tp_park_05` (same size, door not recorded: look) |
| `th_d` | 4x6 | [2, 5] | 12 | `h_black` (same size, door not recorded: look); `kf_tree` (same size, door not recorded: look); `sh_small` (same size, door not recorded: look); `t_house_blue` (same size, door not recorded: look); `w_cot` (same size, door not recorded: look) |
| `gw_drape1` | 2x3 |  | 12 | `fo_fairy_26` (same size, no door); `fo_rustic_04` (same size, no door); `fo_rustic_09` (same size, no door); `hb_shed` (same size, no door); `nt_dpine_sh` (same size, no door) and 20 more |
| `x_boulder_moss` | 2x2 |  | 12 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `hb_salt1` | 2x2 |  | 12 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `x_tree_glass` | 3x4 |  | 11 | `fo_haunted_06` (same size, no door); `hs_jonquil_32` (same size, no door); `nt_blossom` (same size, no door); `nt_lime` (same size, no door); `nt_olive` (same size, no door) and 14 more |
| `cv_lantern` | 12x9 | [6, 8] | 11 | `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square); `pf_g_tree4` (smaller, door on the same square); `sh_cot` (smaller, door on the same square) |
| `lb_lab` | 7x6 | [3, 5] | 11 | `h_cabin` (same size, door not recorded: look); `t_theatre` (same size, door not recorded: look); `kf_flat` (smaller, door on the same square) |
| `ck_boulder` | 2x2 |  | 11 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `hb_salt0` | 2x2 |  | 11 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `th_f` | 4x7 | [1, 6] | 10 | `tp_park_05` (same size, door not recorded: look) |
| `th_ai` | 4x7 | [1, 6] | 10 | `tp_park_05` (same size, door not recorded: look) |
| `th_s` | 3x6 | [1, 5] | 10 | `hs_jonquil_11` (same size, door not recorded: look) |
| `th_aj` | 3x7 | [1, 6] | 10 | `hs_jonquil_25` (same size, door not recorded: look) |
| `th_q` | 4x6 | [2, 5] | 9 | `h_black` (same size, door not recorded: look); `kf_tree` (same size, door not recorded: look); `sh_small` (same size, door not recorded: look); `t_house_blue` (same size, door not recorded: look); `w_cot` (same size, door not recorded: look) |
| `th_ag` | 3x8 | [2, 7] | 9 | `fo_rustic_15` (same size, door not recorded: look) |
| `cs_pool_b` | 2x2 |  | 9 | `ak_fern` (same size, no door); `fo_fairy_18` (same size, no door); `fo_fairy_19` (same size, no door); `fo_fairy_20` (same size, no door); `fo_fairy_21` (same size, no door) and 45 more |
| `th_ac` | 6x9 | [2, 8] | 8 | `tp_garden_14` (same size, door not recorded: look); `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square); `pf_g_tree4` (smaller, door on the same square) |
| `wh_a` | 6x9 | [3, 8] | 8 | `tp_garden_14` (same size, door not recorded: look); `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square) |
| `red_cot` | 7x8 | [3, 6] | 8 | `fo_fairy_03` (same size, door not recorded: look); `gl_flat1` (smaller, door on the same square); `gl_shed` (smaller, door on the same square); `sh_help` (smaller, door on the same square) |
| `red_care` | 7x8 | [3, 6] | 8 | `fo_fairy_03` (same size, door not recorded: look); `gl_flat1` (smaller, door on the same square); `gl_shed` (smaller, door on the same square); `sh_help` (smaller, door on the same square) |
| `th_af` | 3x8 | [1, 7] | 8 | `fo_rustic_15` (same size, door not recorded: look) |
| `th_t` | 3x6 | [1, 5] | 8 | `hs_jonquil_11` (same size, door not recorded: look) |
| `th_h` | 3x6 | [1, 5] | 8 | `hs_jonquil_11` (same size, door not recorded: look) |
| `cs_pool_a` | 3x2 |  | 8 | `fo_fairy_02` (same size, no door); `fo_fairy_04` (same size, no door); `fo_fairy_05` (same size, no door); `fo_fairy_06` (same size, no door); `fo_fairy_31` (same size, no door) and 18 more |
| `cv_customs` | 10x8 | [5, 7] | 7 | `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square); `pf_g_tree4` (smaller, door on the same square); `sh_cot` (smaller, door on the same square) |
| `wh_g` | 7x9 | [3, 8] | 7 | `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square); `pf_g_tree4` (smaller, door on the same square) |
| `sp_inn` | 6x8 | [2, 7] | 7 | `tp_garden_07` (same size, door not recorded: look); `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square); `pf_g_tree4` (smaller, door on the same square) |
| `wh_i` | 6x7 | [2, 6] | 7 | `pf_g_tree4` (same size, same door); `pf_g_tree4p` (same size, door not recorded: look); `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square) |
| `th_g` | 5x8 | [2, 7] | 7 | `kf_hall` (same size, door not recorded: look); `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square) |
| `sp_bake` | 4x7 | [0, 6] | 7 | `tp_park_05` (same size, door not recorded: look) |
| `eb_intake` | 3x2 |  | 7 | `fo_fairy_02` (same size, no door); `fo_fairy_04` (same size, no door); `fo_fairy_05` (same size, no door); `fo_fairy_06` (same size, no door); `fo_fairy_31` (same size, no door) and 18 more |
| `wh_b` | 7x8 | [3, 7] | 6 | `fo_fairy_03` (same size, door not recorded: look); `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square); `pf_g_tree4` (smaller, door on the same square) |
| `th_j` | 6x7 | [3, 6] | 6 | `pf_g_tree4p` (same size, door not recorded: look); `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square) |
| `sp_chand` | 6x7 | [1, 6] | 6 | `pf_g_tree4p` (same size, door not recorded: look) |
| `th_y` | 7x6 | [2, 5] | 6 | `h_cabin` (same size, door not recorded: look); `t_theatre` (same size, door not recorded: look); `kf_flat` (smaller, door on the same square) |
| `sp_cafe` | 5x6 | [1, 5] | 6 | `h_blue` (same size, door not recorded: look); `h_teal` (same size, door not recorded: look); `t_lodge` (same size, door not recorded: look); `t_shop_purple` (same size, door not recorded: look); `t_stall` (same size, door not recorded: look) and 1 more |
| `th_a` | 4x7 | [1, 6] | 6 | `tp_park_05` (same size, door not recorded: look) |
| `th_b` | 3x8 | [1, 7] | 6 | `fo_rustic_15` (same size, door not recorded: look) |
| `th_o` | 3x7 | [1, 6] | 6 | `hs_jonquil_25` (same size, door not recorded: look) |
| `pf_g_tree4_ice` | 6x7 | [2, 6] | 5 | `pf_g_tree4` (same size, same door); `pf_g_tree4p` (same size, door not recorded: look); `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square) |
| `wh_d` | 7x9 | [3, 8] | 5 | `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square); `pf_g_tree4` (smaller, door on the same square) |
| `pf_g_tree4p_ice` | 6x7 |  | 5 | `pf_g_tree4p` (same size, no door) |
| `blue_flat` | 6x6 | [3, 4] | 5 | `gl_flat1` (same size, same door); `t_crates_b` (same size, door not recorded: look); `w_house` (same size, door not recorded: look); `gl_shed` (smaller, door on the same square) |
| `blue_mart` | 6x6 | [2, 4] | 5 | `t_crates_b` (same size, door not recorded: look); `w_house` (same size, door not recorded: look); `gl_shed` (smaller, door on the same square) |
| `th_ab` | 5x9 | [2, 8] | 5 | `lh_ferrow` (same size, door not recorded: look); `tp_park_01` (same size, door not recorded: look); `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square) |
| `wh_f` | 5x9 | [2, 8] | 5 | `lh_ferrow` (same size, door not recorded: look); `tp_park_01` (same size, door not recorded: look); `kf_aframe` (smaller, door on the same square); `kf_flat` (smaller, door on the same square) |
| `turn_cot` | 7x8 | [3, 6] | 5 | `fo_fairy_03` (same size, door not recorded: look); `gl_flat1` (smaller, door on the same square); `gl_shed` (smaller, door on the same square); `sh_help` (smaller, door on the same square) |
| `turn_shed` | 4x6 | [1, 4] | 5 | `gl_shed` (same size, same door); `h_black` (same size, door not recorded: look); `kf_tree` (same size, door not recorded: look); `sh_small` (same size, door not recorded: look); `t_house_blue` (same size, door not recorded: look) and 1 more |
| `pf_g_tree2_ice` | 4x6 |  | 5 | `h_black` (same size, no door); `kf_tree` (same size, no door); `sh_small` (same size, no door); `t_house_blue` (same size, no door); `w_cot` (same size, no door) |

## What this cannot tell you

- Who drew the 2026-12-02 plates. They are counted apart, neither as code-made nor as real.
- Anything about the other sheets (interiors, the Halls). They went through the same regrade and have drawn blocks of their own; they want the same inventory.
- Whether a stand-in suits the place. The sizes and doors are checked; the choice is a person's.
- Which kit drew a piece, where the kit could not be run here (tdraw.py city_pieces() (FileNotFoundError)): those are named by elimination.
