#!/usr/bin/env python3
"""mapgen/layouts/crownhaven_finale.py — Act V Batch 5C-2 (Part A): Crownhaven Temple-Arena, Accord Palace
Entrance Hall & Concordance Spire Interiors (5 Maps: 490, 491, 492, 493, 494).

Companion module `mapgen/layouts/crownhaven_districts.py` builds the 5 Crownhaven outdoor districts
(495, 496, 497, 498, 499).

Native Prismfall v2 Sovereign Finale & Battle Spire Interior Architecture (TS 59 PF Rejuv Manor —
the canonical Prismfall v2 Grand Interior tileset matching 484/485/487/488, because vanilla TS 38
does not exist in Tilesets.rxdata and TS 40 is Prismfall Wilds):
  - 490 Temple-Arena of the Blessing - Hall of Eighteen Doors (25x19, TS 59, Battle Elite, :GRAND_STAGE)
      * Grand imperial ivory-marble & gold rotunda/waiting hall honoring all 18 Wardens (Dorian -> Sigrun)
        via 18 ceremonial badge-plinths/banners (6 West, 6 North Sanctuary, 6 East — live `pf_banner_read(1..18)`!),
        central `lm_sun` prism medallion & crimson processional runner, Pre-Championship Full-Heal Sanctuary
        (SW attendant counter), Festival PC Terminal (`pbPokeCenterPC`) & Official Bracket/Exhibition Desk (SE),
        Professor Larch pre-Final warning (`40_SCRIPT_CH21.md`), South Exit <-> 495 Processional Plaza,
        North Grand Archway <-> 491 Altar Stage!
  - 491 Temple-Arena of the Blessing - Altar Stage (25x19, TS 59, Battle Elite, :PRISM_ARENA)
      * THE CLIMAX ARENA OF PRISMFALL! Gleaming ivory marble, Pal G stained-glass prism apse, central
        `mn_oculus` Prism Oculus & golden `lm_sun` stage floor, 18 Concordance Ring Plate Pylons
        (`Pylon 1`..`Pylon 18` with self-switch A/B/C/D pages compatible with `018_Crownhaven.rb` &
        `033_Finale.rb`!), East/West Delegation Viewing Galleries, Arena Stands Glassfall Sliver (`S630`),
        and complete canon Ch20 Opening Ceremony -> R16 -> QF -> SF (K8 + Morwen's Letter) -> Ch21 Final
        (Valen) -> Coronation (`:ch21_crown`) -> Hijack (`:ch21_hand` + `019_Scenes_Finale.rb` hook points) ->
        Allies Montage (`pf_finale_montage`) -> Tag Battle (`pf_finale_tag_battle`) -> Hijacker -> Arceus
        True Finale (`:ARCEUS` + 18 Warden locks) -> Valen's Farewell -> `:ch21_final` -> `Prismfall.trigger_ending`
        -> Postgame 18-Plate Convergence!
  - 492 Accord Palace - Entrance Hall (25x19, TS 59, Hall of Fame, :GRAND_STAGE)
      * Majestic crimson-damask & white-marble royal reception vestibule with twin grand marble staircases
        ascending to a north mezzanine balcony, Accord Treaty Plaque, royal honor guard, tapestry & armor
        alcoves, Banquet Herald & Accord Steward, South Exit <-> 486 Accord Palace Court of Wardens `(27, 11)`,
        West Royal Wing Door -> 487 Sovereign's Throne Room `(16, 32)`, East Royal Wing Door -> 488 Gallery
        of Plates `(24, 20)`!
  - 493 Concordance Spire - Lobby (Battle Tower) (25x19, TS 59, Hall of Fame, :NONE)
      * Sleek vaulted steel-gold & ivory-marble Archive & Battle Spire lobby:
        - Challenge Reception Desk: interactive Concordance Spire 3-Bout Streak Challenge (V621/V622/V623 BP)
          + full 18-Warden **Warden's Gauntlet** (all 18 verified PBS v98 / Juno v60-62 Lv 100 pure no-field
          battles, honoring `Prismfall::Finale.refusers` & setting `S267` / `V143 = 4`!).
        - Professor Larch (`pf_trial_talk(:PG_LARCH_TEA)` + `pf_registry_larch` P1 Registry & P6.1 Black Card!)
          and the **Postgame Registry Easel Board** (`pf_registry_board`!).
        - Healing Attendant + Spire PC Terminal (`pbPokeCenterPC`), BP Exchange Clerk, Archive Scholar,
          South Exit <-> 498 Concordance Spire Exterior `(18, 15)`, North Elevator <-> 494 Spire Arena!
  - 494 Concordance Spire - Arena (25x19, TS 59, Battle Elite, :GRAND_STAGE)
      * Sleek high-elevation obsidian-prism & marble championship battle floor at the Spire apex, flanking
        spectator galleries with spotlights & monitors, central `lm_sun` battle pad, Judge/Announcer Dais
        (direct Warden's Gauntlet & Spire Exhibition Arena bouts!), Dorian & Sigrun antechamber stand-ins
        (`41_SCRIPT_POSTGAME.md` P4 canon lines!), South Elevator <-> 493 Concordance Spire Lobby `(12, 6)`!

Run:
    /usr/bin/python3 -I mapgen/layouts/crownhaven_finale.py
"""
import os
import sys

import numpy as np

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from rkit import P1
from cavekit import FLOOR, TER
import rcompose as RC
import passguard as PG

# Read-only reuse of verified Crownhaven Part 1 helpers & constants (NEVER edit Part 1 files!)
import crownhaven_capital as CC
import crownhaven_palace as CP

TID_MANOR = CP.TID_MANOR  # 59 PF Rejuv Manor
CH_POS = CC.CH_POS

# Canonical Story Switches & Variables (design/FLAGS.md)
S_CH20_CEREMONY = CC.S_CH20_CEREMONY  # 156
S_CH20_MASQUES = CC.S_CH20_MASQUES    # 157
S_CH20_AUDIENCE = CC.S_CH20_AUDIENCE  # 158
S_CH21_FINALE = CC.S_CH21_FINALE      # 159
S_POSTGAME = CC.S_POSTGAME            # 160
S_RUIN_ROUTE = CC.S_RUIN_ROUTE        # 193
S_PG_GAUNTLET = 267                   # Warden's Gauntlet cleared (opens Tier 3 + Black Card!)

# Local Batch 5C-2 Crownhaven switches/variables (100% free repo-wide: 629..635, vars 621..624!)
S_ALCREMIE_GIFT = 629
S_SLIVER_ARENA = 630
S_SLIVER_SPIRE = 631
S_LARCH_SLIVER_100 = 632
S_WARDEN_GAUNTLET_INTRO = 633

V_SPIRE_STREAK = 621
V_SPIRE_BEST = 622
V_SPIRE_BP = 623

# Gym-order Plate & Warden metadata (1..18)
WARDENS_18 = CP.PLATE_LORE_18


# =================================================================================================
# Shared helpers for TS 59 25x19 Grand Interiors
# =================================================================================================
def _place_north_portal_frame(m, cx=12, style='arena'):
    """Dress the grand north archway/elevator on the 3-row north wall (y=2..4) with a walkable threshold at y=5."""
    if style == 'spire':
        # Sleek metallic Spire Elevator doors on north wall (y=2..4)
        m.on('lm_lift', cx - 1, 2)
        m.late.append((1, cx - 2, 4, P1('lm_banner_w')))
        m.late.append((1, cx + 2, 4, P1('lm_banner_w')))
        m.on('lm_arclamp', cx - 3, 2)
        m.on('lm_arclamp', cx + 3, 2)
    else:
        # Monumental gilded Temple-Arena Cathedral Portal on north wall (y=2..4)
        m.on('mn_oculus', cx - 1, 2)
        m.on('lm_sdoor', cx, 3)
        m.on('fw_brazier', cx - 2, 4)
        m.on('fw_brazier', cx + 2, 4)
        m.on('mn_statue', cx - 3, 4)
        m.on('mn_statue', cx + 3, 4)


def _banner_inspect_rb(num, pname, ptype, warden, kingdom):
    """Live banner/door plaque script honoring Tamsin's Consent display (pf_banner_read) & Warden lore."""
    return (
        f'pbMessage(_INTL("DOOR {num} — {pname.upper()} ({ptype}) · Warden {warden} of {kingdom}."))\n'
        f'if defined?(pf_banner_read) && $game_variables[141].to_i >= 2\n'
        f'  pf_banner_read({num})\n'
        f'end'
    )


def _pylon_inspect_rb(num, pname, ptype, warden):
    """Live Concordance Ring Pylon script showing Plate status & post-Arceus lock record."""
    return (
        f'st = (defined?(pf_lock_state) ? pf_lock_state({num}) : nil)\n'
        f'if st == :released\n'
        f'  pbMessage(_INTL("PYLON {num} ({pname} Plate — {warden}): The golden lock lies open and warm. {warden} released the Plate freely."))\n'
        f'elsif st == :refused || st == :forced\n'
        f'  pbMessage(_INTL("PYLON {num} ({pname} Plate — {warden}): Scorched violet-dark where the golden lock was torn apart."))\n'
        f'elsif $game_switches[156]\n'
        f'  pbMessage(_INTL("PYLON {num} ({pname} Plate — {warden}): The {ptype} reliquary burns bright inside the Concordance Ring."))\n'
        f'else\n'
        f'  pbMessage(_INTL("PYLON {num} ({pname} Plate — {warden}): An empty marble-and-gold cradle waiting for the Opening Ceremony."))\n'
        f'end'
    )


def _warden_gauntlet_rb():
    """Complete playable 18-Warden Lv 100 Pure (No-Field) Warden's Gauntlet using verified PBS v98 / Juno v60-62 teams!"""
    return (
        'if !$game_switches[160]\n'
        '  pbMessage(_INTL("Spire Receptionist: The Warden\'s Gauntlet opens once the Festival of Champions concludes and the sky settles!"))\n'
        'else\n'
        '  pbMessage(_INTL("Spire Receptionist: THE WARDEN\'S GAUNTLET — All eighteen Wardens of Velmora, Lv. 100, back-to-back with no Field Effects and no Bag items."))\n'
        '  if pbConfirmMessage(_INTL("Enter the Warden\'s Gauntlet? (Your party will be healed before starting and after the run.)"))\n'
        '    pbFadeOutIn { $player.heal_party if $player }\n'
        '    refusers = (defined?(Prismfall::Finale) ? Prismfall::Finale.refusers : [])\n'
        '    j_ver = (defined?(Prismfall::Rival) ? Prismfall::Rival.version_for(6) : 60)\n'
        '    roster = [\n'
        '      [1, :LEADER_DORIAN, "Dorian", 98],\n'
        '      [2, :LEADER_TAMSIN, "Tamsin", 98],\n'
        '      [3, :LEADER_MARISOL, "Marisol", 98],\n'
        '      [4, :LEADER_ROOK, "Rook", 98],\n'
        '      [5, :LEADER_SAHAR, "Sahar", 98],\n'
        '      [6, :LEADER_CORVIN, "Corvin", 98],\n'
        '      [7, :LEADER_BRANN, "Brann", 98],\n'
        '      [8, :LEADER_KAITO, "Kaito", 98],\n'
        '      [9, :LEADER_JUNO, "Juno", j_ver],\n'
        '      [10, :LEADER_ANJA, "Anja", 98],\n'
        '      [11, :LEADER_ODESSA, "Odessa", 98],\n'
        '      [12, :LEADER_ILSA, "Ilsa", 98],\n'
        '      [13, :LEADER_BASTIAN, "Bastian", 98],\n'
        '      [14, :LEADER_YSOLDE, "Ysolde", 98],\n'
        '      [15, :LEADER_MAGNUS, "Magnus", 98],\n'
        '      [16, :LEADER_NYX, "Nyx", 98],\n'
        '      [17, :LEADER_CELESTINE, "Celestine", 98],\n'
        '      [18, :LEADER_SIGRUN, "Sigrun", 98]\n'
        '    ]\n'
        '    beaten = 0\n'
        '    aborted = false\n'
        '    roster.each do |gym, ttype, tname, tver|\n'
        '      if refusers.include?(gym)\n'
        '        pline = (Prismfall::Finale.pedestal_line(gym) rescue nil)\n'
        '        pbMessage(_INTL("Pedestal {1} ({2}) stands empty. {3}", gym, tname, pline || "No Warden answered the summons."))\n'
        '      else\n'
        '        pbMessage(_INTL("GAUNTLET BOUT {1}/18 — Warden {2} steps onto the Spire floor! (Pure rules: no Field Effects, no Bag items.)", gym, tname))\n'
        '        setBattleRule("canLose")\n'
        '        setBattleRule("noBagItems")\n'
        '        setBattleRule("field", :NONE) if defined?(FieldEffects)\n'
        '        won = (TrainerBattle.start([ttype, tname, tver]) ? true : false)\n'
        '        if won\n'
        '          beaten += 1\n'
        '          pbFadeOutIn { $player.heal_party if $player }\n'
        '          if gym < 18 && !pbConfirmMessage(_INTL("Warden {1} defeated! ({2} wins). Continue to the next Warden?", tname, beaten))\n'
        '            aborted = true\n'
        '            break\n'
        '          end\n'
        '        else\n'
        '          pbMessage(_INTL("Warden {1} held the line! You cleared {2} Gauntlet bouts this attempt.", tname, beaten))\n'
        '          pbFadeOutIn { $player.heal_party if $player }\n'
        '          aborted = true\n'
        '          break\n'
        '        end\n'
        '      end\n'
        '    end\n'
        '    if !aborted\n'
        '      $game_switches[267] = true\n'
        '      $game_variables[143] = 4 if $game_variables[143].to_i < 4\n'
        '      $game_variables[623] = $game_variables[623].to_i + 50\n'
        '      pbMEPlay("Badge get") rescue nil\n'
        '      pbMessage(_INTL("THE WARDEN\'S GAUNTLET IS CLEARED! All eighteen pedestals bow to the Champion of Velmora! (+50 Spire BP)"))\n'
        '      pbMessage(_INTL("Spire Receptionist: Word will reach Professor Larch at the Registry board right away — Tier 3 cards and a sealed black card may await you!"))\n'
        '      (Prismfall::Trials::Registry.refresh_tiers if defined?(Prismfall::Trials::Registry)) rescue nil\n'
        '    end\n'
        '  end\n'
        'end'
    )


def _spire_streak_rb():
    """Interactive Concordance Spire 3-Bout Battle Tower Streak Challenge using verified PBS Lv 88-100 opponents!"""
    return (
        'pbMessage(_INTL("Spire Challenge Desk: Complete a 3-bout Spire Streak with no Bag items! Each bout heals your team afterward and awards Battle Points."))\n'
        'if pbConfirmMessage(_INTL("Begin a 3-bout Concordance Spire Streak Challenge?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pool = [\n'
        '    [:WEAVER, "Maud", 0],\n'
        '    [:HARPOONER, "Sten", 0],\n'
        '    [:STREAMER, "Kiri", 0],\n'
        '    [:FOREMAN, "Dunmore", 0],\n'
        '    [:MOON_BROKER, "Silas", 0],\n'
        '    [:WYRM_RIDER, "Tova", 0],\n'
        '    [:LAMP_RUNNER, "Tansy", 0],\n'
        '    [:WELL_KEEPER, "Nasim", 0],\n'
        '    [:LANTERN_ACOLYTE, "Osric", 0],\n'
        '    [:EMBALMER, "Thessaly", 0],\n'
        '    [:WARDGUARD, "Aldous", 0],\n'
        '    [:CANTOR, "Anselm", 0]\n'
        '  ]\n'
        '  valid = pool.select { |tt, nm, v| GameData::Trainer.exists?(tt, nm, v) rescue false }\n'
        '  if valid.empty?\n'
        '    pbMessage(_INTL("Spire Challenge Desk: No challengers are queued at the elevator right now."))\n'
        '  else\n'
        '    wins = 0\n'
        '    3.times do |bidx|\n'
        '      pick = valid[(($game_variables[621].to_i + bidx * 5 + rand(valid.length)) % valid.length)]\n'
        '      pbMessage(_INTL("SPIRE BOUT {1}/3 — Challenger {2} steps forward!", bidx + 1, pick[1]))\n'
        '      setBattleRule("canLose")\n'
        '      setBattleRule("noBagItems")\n'
        '      won = (TrainerBattle.start(pick) ? true : false)\n'
        '      pbFadeOutIn { $player.heal_party if $player }\n'
        '      if won\n'
        '        wins += 1\n'
        '        $game_variables[621] = $game_variables[621].to_i + 1\n'
        '        if $game_variables[621].to_i > $game_variables[622].to_i\n'
        '          $game_variables[622] = $game_variables[621].to_i\n'
        '        end\n'
        '      else\n'
        '        pbMessage(_INTL("Challenger {1} ended your streak at {2} consecutive wins! Your streak counter resets to 0.", pick[1], $game_variables[621].to_i))\n'
        '        $game_variables[621] = 0\n'
        '        break\n'
        '      end\n'
        '    end\n'
        '    if wins == 3\n'
        '      bp_gain = 15 + [($game_variables[621].to_i / 3) * 5, 25].min\n'
        '      $game_variables[623] = $game_variables[623].to_i + bp_gain\n'
        '      pbMEPlay("Slots win") rescue nil\n'
        '      pbMessage(_INTL("3-BOUT SET CLEARED! Current Spire Streak: {1} (Best: {2}). Earned +{3} BP (Total: {4} BP)!", $game_variables[621].to_i, $game_variables[622].to_i, bp_gain, $game_variables[623].to_i))\n'
        '    end\n'
        '  end\n'
        'end'
    )


# =================================================================================================
# 1. MAP 490 — TEMPLE-ARENA OF THE BLESSING - HALL OF EIGHTEEN DOORS (25x19, TS 59, Battle Elite)
# =================================================================================================
def build_490():
    W, H = 25, 19
    m = CP.CrownhavenHall(W, H, seed=490, wall_pal='Y', floor_pal='Y')
    R_box = m.room_box

    # Grand Imperial Rotunda / Champion's Waiting Hall:
    # Walkable interior x=2..22 (21w), y=5..16 (12h); north vaulted marble wall y=2..4; south foyer x=11..13, y=17..18!
    R_box(2, 3, 22, 16, FLOOR, 'Y', 'Y')
    m.box(11, 17, 13, 18, FLOOR)
    m.plan_cliffs(rows=3)

    # Gleaming Ivory-Marble Sanctuary Floor + Warm Ashlar Preparation Wings
    m.floor_zone(2, 5, 22, 16, 'plaza')
    m.floor_zone(11, 17, 13, 18, 'plaza')
    m.floor_zone(3, 12, 8, 16, 'pave')       # SW Pre-Championship Healing Sanctuary floor
    m.floor_zone(16, 12, 21, 16, 'pave')     # SE PC Terminal & Official Bracket Wing floor

    # Golden Processional Inlays, Central Sunburst Medallion & Crimson Royal Runner
    m.gold_inlay(3, 6, 21, 15)
    m.gold_line([(10, y) for y in range(6, 17)], kind='v')
    m.gold_line([(14, y) for y in range(6, 17)], kind='v')
    m.sun_mosaic(10, 8)                      # Central Prism Rotunda Medallion (10..14, 8..12)!
    m.rug('R', 11, 5, 13, 7, medallion=False)
    m.rug('R', 11, 13, 13, 18, medallion=False)
    m.rug('B', 4, 13, 7, 15, medallion=False)
    m.rug('B', 17, 13, 20, 15, medallion=False)

    # North Grand Archway -> 491 Altar Stage (framed by Oculus, double bronze doors, braziers & statues!)
    _place_north_portal_frame(m, cx=12, style='arena')
    for wx in (4, 6, 8, 16, 18, 20):
        m.on('mn_window', wx, 2)
    m.on('mn_chandelier', 11, 8)
    m.late.append((1, 11, 18, P1('mn_mat')))
    m.late.append((1, 12, 18, P1('mn_mat')))

    # 18 Ceremonial Badge-Plinths / Pillars honoring all 18 Wardens (Dorian -> Sigrun):
    # - 6 along North Sanctuary Wall (y=4 solid wall-base plinths: x=4, 6, 8, 16, 18, 20 — Wardens 1..6!)
    # - 6 along West Colonnade (x=2, y=6, 8, 10, 12, 14, 16 — Wardens 7..12!)
    # - 6 along East Colonnade (x=22, y=6, 8, 10, 12, 14, 16 — Wardens 13..18!)
    plinth_coords = (
        [(4, 4), (6, 4), (8, 4), (16, 4), (18, 4), (20, 4)] +
        [(2, 6), (2, 8), (2, 10), (2, 12), (2, 14), (2, 16)] +
        [(22, 6), (22, 8), (22, 10), (22, 12), (22, 14), (22, 16)]
    )
    for px, py in plinth_coords:
        if py == 4:
            m.late.append((1, px, py, P1('lm_banner_w')))
        else:
            m.on('mn_plinth', px, py)

    # Decorative Flanking Columns & Candelabras in the Waiting Rotunda
    for cx, cy in ((5, 7), (19, 7), (8, 11), (16, 11)):
        m.on('nr_col', cx, cy)
    m.on('mn_candelabra', 8, 6)
    m.on('mn_candelabra', 16, 6)

    # SW Pre-Championship Full-Heal Sanctuary Desk (`lm_counter_l/m/r` at x=4..6, y=13)
    m.late.append((1, 4, 13, P1('lm_counter_l')))
    m.late.append((1, 5, 13, P1('lm_counter_m')))
    m.late.append((1, 6, 13, P1('lm_counter_r')))
    m.on('mn_palm', 3, 15)

    # SE PC Terminal (`lm_monitors` solid at (19..20, 13..14)!) & Official Desk (`lm_desk` at (17..18, 13))
    m.on('lm_monitors', 19, 13)              # 2x2 PC Terminal (solid at (19..20, 13..14)!)
    m.on('lm_desk', 16, 13)                  # 2x1 Festival Official Desk at (16..17, 13)
    m.on('mn_palm', 21, 15)

    E = []
    # Bidirectional South Exit -> 495 Temple-Arena Processional Plaza (tile south of cv_lantern door (25, 13)!)
    for idx, ex in enumerate((11, 12, 13)):
        E.append({
            'type': 'warp', 'name': f'Exit to Processional Plaza {idx + 1}', 'at': [ex, 18],
            'to': {'map': 495, 'x': 25, 'y': 14, 'dir': 'down'}, 'se': 'Door enter',
        })
    # Bidirectional North Grand Portal -> 491 Temple-Arena Altar Stage (12, 17, 'up')!
    for idx, nx in enumerate((11, 12, 13)):
        E.append({
            'type': 'warp', 'name': f'To Altar Stage {idx + 1}', 'at': [nx, 5],
            'to': {'map': 491, 'x': 12, 'y': 17, 'dir': 'up'}, 'se': 'Door enter',
        })

    # All 18 Ceremonial Door / Badge Plinths (100% solid tiles -> ZERO over_trigger!)
    for i, (px, py) in enumerate(plinth_coords):
        num, pname, ptype, warden, kingdom, _lore = WARDENS_18[i]
        E.append({
            'type': 'event', 'name': f'Door {num} ({warden})', 'at': [px, py],
            'pages': [{'trigger': 'action', 'commands': [{'script': _banner_inspect_rb(num, pname, ptype, warden, kingdom)}]}],
        })

    # Pre-Championship Full-Heal Sanctuary Nurse (behind SW counter at (5, 12) + front counter trigger at (5, 13)!)
    heal_rb = (
        'pbMessage(_INTL("Sanctuary Healer: Welcome to the Hall of Eighteen Doors, Challenger! Before you step onto the Altar Stage, let us restore your team completely."))\n'
        'if pbConfirmMessage(_INTL("Restore your Pokémon to full health and PP?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMEPlay("Pkmn healing") rescue nil\n'
        '  pbMessage(_INTL("Sanctuary Healer: All healed and shining! Eighteen doors stand behind you — walk onto the Ring with your head high."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Sanctuary Healer', 'at': [5, 12],
        'pages': [{'graphic': {'sprite': 'NPC 19', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': heal_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Sanctuary Counter', 'at': [5, 13],
        'pages': [{'trigger': 'action', 'commands': [{'script': heal_rb}]}],
    })

    # Festival PC Terminal (solid tile `(19, 14)` -> `pbPokeCenterPC`!)
    pc_rb = (
        'pbSEPlay("PC access") rescue nil\n'
        'pbPokeCenterPC'
    )
    E.append({
        'type': 'event', 'name': 'Festival PC Terminal', 'at': [19, 14],
        'pages': [{'trigger': 'action', 'commands': [{'script': pc_rb}]}],
    })

    # Festival Official — Bracket, Exhibitions & Stage Briefing (behind SE desk at (17, 12) + front desk `(17, 13)`!)
    desk_rb = (
        'if !defined?(Prismfall::Festival)\n'
        '  pbMessage(_INTL("Festival Official: Step through the northern archway to enter the Altar Stage."))\n'
        'else\n'
        '  cmds = [_INTL("View Festival Bracket"), _INTL("Exhibition Matches"), _INTL("Current Stage Status"), _INTL("Cancel")]\n'
        '  ch = pbMessage(_INTL("Festival Official: How may the Championship Desk assist you?"), cmds, cmds.length)\n'
        '  if ch == 0\n'
        '    Prismfall::Festival.show_bracket rescue pbMessage(_INTL("The bracket is being prepared."))\n'
        '  elsif ch == 1\n'
        '    res = (Prismfall::Festival.exhibition_menu rescue nil)\n'
        '    if res.nil?\n'
        '      pbMessage(_INTL("Festival Official: No exhibition bouts are posted at the moment — check back on Day 3 or after earlier rounds conclude!"))\n'
        '    end\n'
        '  elsif ch == 2\n'
        '    if Prismfall::Festival.finished?\n'
        '      pbMessage(_INTL("Festival Official: The Festival of Champions has concluded! The Concordance Spire Battle Tower is now open to the Champion."))\n'
        '    elsif Prismfall::Festival.active?\n'
        '      st_nm = Prismfall::Festival.current_stage_name\n'
        '      opp_nm = Prismfall::Festival.current_opponent_name\n'
        '      pbMessage(_INTL("Festival Official: Day {1} — Next Stage: {2} (Scheduled opponent: {3}). Proceed north onto the Altar Stage when ready!", Prismfall::Festival.day, st_nm, opp_nm))\n'
        '    else\n'
        '      pbMessage(_INTL("Festival Official: Once the Opening Draw is completed on Basilica Close, step onto the Altar Stage north of here for the Opening Ceremony!"))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Festival Official', 'at': [17, 12],
        'pages': [{'graphic': {'sprite': 'NPC 20', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': desk_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Festival Desk', 'at': [17, 13],
        'pages': [{'trigger': 'action', 'commands': [{'script': desk_rb}]}],
    })

    # Professor Larch at the Players' Tunnel (Canon Ch21 Dawn warning + Ch20/Postgame lines!)
    larch_rb = (
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,happy]Professor Larch: Eighteen empty doors and a plain blue sky above the dome. Come see my Registry board in the Concordance Spire lobby when you\'re ready."))\n'
        'elsif $game_variables[141].to_i >= 14 || $game_variables[102].to_i >= 21\n'
        '  pbMessage(_INTL("Professor Larch stands by the players\' tunnel, her wooden board of eleven brass lamps tucked under her arm — all eleven still dark."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Professor Larch: One thing. Don\'t let him make you a part. He\'s very good at parts."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,sad]Professor Larch: ...And win. I\'d like to see you win. I\'ve never seen anyone I love win anything."))\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Professor Larch: Eighteen doors, eighteen Wardens — and every stone underneath this hall is humming like an over-wound dynamo. Rest at the healer\'s desk before every round."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Professor Larch', 'at': [9, 7],
        'pages': [{'graphic': {'sprite': 'LARCH', 'dir': 'right'}, 'trigger': 'action', 'commands': [{'script': larch_rb}]}],
    })

    # Waiting Room Champion Attendant & Visiting Delegate
    E.append(CC._make_npc('Tunnel Herald', (15, 7), 'NPC 14', 'left', [
        "Tunnel Herald: Beyond this archway lies the Altar Stage and the Concordance Ring. Forty thousand voices fill the galleries above.",
        "Tunnel Herald: Every badge plinth ringing this hall honours one of Velmora's eighteen Wardens, in order from Ferrow's Landing to Wyrmrest.",
    ]))
    E.append(CC._make_npc('Edda', (9, 14), 'EDDA', 'up', [
        "\\pf[EDDA,neutral]Edda: Told you I had a bet on, sprog. I bet on you walking out of that arena on your own two feet. Long odds are the only ones worth taking.",
    ]))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR)
    CP._apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(11, 5), (12, 5), (13, 5), (11, 18), (12, 18), (13, 18)])

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E], 'Map 490 Temple-Arena - Hall of Eighteen Doors')
    CC._verify_map_strict(
        Lr, TID_MANOR, E, start=(12, 17), label='490 Temple-Arena - Hall of Eighteen Doors',
        check_rubric=False, outdoor=False,
        must_be_clear=[(12, 17), (11, 18), (12, 18), (13, 18), (11, 5), (12, 5), (13, 5), (12, 6), (5, 14), (19, 15)],
        max_cut_pct=2.0,
    )

    spec = {
        'id': 490,
        'name': 'Temple-Arena of the Blessing - Hall of Eighteen Doors',
        'parent': 480,
        'bgm': 'Battle Elite',
        'map_audio': {'bgs': ''},
        'tone': [6, 5, 6, 0],
        'metadata': {
            'ShowArea': True,
            'MapPosition': CH_POS,
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    CC._write_spec(
        490, Lr, spec, '490_temple_arena_hall_of_eighteen_doors.yaml',
        '# GENERATED by mapgen/layouts/crownhaven_finale.py (Batch 5C-2 Grand v2): 490 Temple-Arena - Hall of Eighteen Doors (25x19, TS 59).\n',
    )
    return Lr


# =================================================================================================
# 2. MAP 491 — TEMPLE-ARENA OF THE BLESSING - ALTAR STAGE (25x19, TS 59, :PRISM_ARENA, Battle Elite)
#    THE CLIMAX ARENA OF PRISMFALL! 18 Concordance Ring Pylons, Prism Oculus, Delegation Galleries,
#    Ch20 Opening Ceremony / R16 / QF / SF + Ch21 Final / Coronation / Hijack / Allies Montage /
#    Tag Battle / Hijacker / Arceus True Finale / :ch21_final / Endings / Postgame Convergence!
# =================================================================================================
def _finale_stage_controller_rb():
    """Complete verified Ruby controller for Ch20 Festival stages, Ch21 Sovereign Climax, & Postgame Convergence!"""
    return (
        'if $game_switches[160]\n'
        '  if defined?(Prismfall::Trials) && Prismfall::Trials.active?(:PG_ARCEUS) && !$game_switches[294] && !(Prismfall.ruin_route? rescue false)\n'
        '    pbMessage(_INTL("The eighteen Wardens kneel around the quiet Concordance Ring, empty-handed, because they want to see."))\n'
        '    pbMessage(_INTL("Arceus: Little light. You came back. I said I would not take what is not given. Will you give me a test?"))\n'
        '    if pbConfirmMessage(_INTL("Begin the 18-Plate Convergence battle with Arceus?"))\n'
        '      pf_ring_light if defined?(pf_ring_light)\n'
        '      setBattleRule("field", :PRISM_ARENA) if defined?(FieldEffects)\n'
        '      setBattleRule("canLose")\n'
        '      setBattleRule("outcomeVar", 1)\n'
        '      pk = Pokemon.new(:ARCEUS, 100)\n'
        '      (Prismfall::Festival::ARCEUS_SETUP.call(pk) if defined?(Prismfall::Festival::ARCEUS_SETUP)) rescue nil\n'
        '      won = ((WildBattle.start(pk) && [1, 4].include?($game_variables[1])) ? true : false)\n'
        '      if won\n'
        '        $game_switches[294] = true\n'
        '        (Prismfall::Trials.complete(:PG_ARCEUS) if defined?(Prismfall::Trials)) rescue nil\n'
        '        pbMessage(_INTL("Arceus: Not chained. Not bought. Given."))\n'
        '      end\n'
        '    end\n'
        '  else\n'
        '    pbMessage(_INTL("The Concordance Ring lies still beneath clear sunlight pouring through the Prism Oculus."))\n'
        '    if defined?(Prismfall::Festival) && pbConfirmMessage(_INTL("Inspect the Festival Bracket archive or challenge an Exhibition bout?"))\n'
        '      ch = pbMessage(_INTL("Altar Stage Archive:"), [_INTL("Festival Bracket"), _INTL("Exhibition Match"), _INTL("Step back")], 3)\n'
        '      if ch == 0\n'
        '        Prismfall::Festival.show_bracket rescue nil\n'
        '      elsif ch == 1\n'
        '        res = (Prismfall::Festival.exhibition_menu rescue nil)\n'
        '        pbMessage(_INTL("No exhibitions are scheduled today.")) if res.nil?\n'
        '      end\n'
        '    end\n'
        '  end\n'
        'elsif !$game_switches[156]\n'
        '  # ---- CH20 DAY 1: THE OPENING CEREMONY & WHITE VISION ----\n'
        '  pbMessage(_INTL("Dusk inside the Meridian Prism Arena. Forty thousand spectators fill the marble galleries while the Choir chants from the loft."))\n'
        '  if pbConfirmMessage(_INTL("Begin the Opening Ceremony of the Festival of Champions?"))\n'
        '    (Prismfall::Festival.start(force: true) if defined?(Prismfall::Festival) && !Prismfall::Festival.started?) rescue nil\n'
        '    (Prismfall::Festival.set_day(1) if defined?(Prismfall::Festival)) rescue nil\n'
        '    pbMessage(_INTL("One by one, in gym order from Ferrow\'s Landing to Wyrmrest, eighteen Wardens descend the Sovereign\'s Stair and seat their Plates inside the Concordance Ring."))\n'
        '    pf_ring_light if defined?(pf_ring_light)\n'
        '    pbMessage(_INTL("At the Ring\'s centre stands Sovereign Valen in white, the cracked Crown on his brow. Slowly, he pulls off his grey glove."))\n'
        '    pbMessage(_INTL("His arm is clear crystal all the way to the shoulder, catching eighteen colours at once. A hush ripples through forty thousand people."))\n'
        '    pbMessage(_INTL("The Choir sings the half-Hymn. The Ring flares in eighteen colours, and the shard inside your chest answers."))\n'
        '    pf_ceremony_vision(hold: 0.6) if defined?(pf_ceremony_vision)\n'
        '    pbMessage(_INTL("In the blinding white: a vast wheel of light with eighteen empty places — and one eye opening."))\n'
        '    pbMessage(_INTL("???: ...Little light. You have carried me far."))\n'
        '    if defined?(pf_ceremony_vision_end)\n'
        '      pf_ceremony_vision_end(12)\n'
        '      $game_screen.start_tone_change(Tone.new(6, 5, 6, 0), 16) if $game_screen\n'
        '      pbWait(0.8) if defined?(pbWait)\n'
        '    end\n'
        '    pbMessage(_INTL("You catch your breath as the white fades. Down on the Ring, Sovereign Valen is looking straight at you. Across the floor, Ilsa pulls off her earmuffs and flinches."))\n'
        '    if (Prismfall::Choices.get(:ch16_rook) == :hold rescue false)\n'
        '      pbMessage(_INTL("Suddenly every screen in the arena flickers — Rook\'s Rotom hijacks the broadcast with Spire footage of Sabine Kroll! Voss barely blinks: \\"Rogue contractor. The inquiry continues.\\""))\n'
        '    end\n'
        '    $game_switches[156] = true\n'
        '    $game_variables[141] = 2 if $game_variables[141].to_i < 2\n'
        '    pbMessage(_INTL("OPENING CEREMONY COMPLETE — Round of 16 opens on the Altar Stage! (Look for the Arena Usher in Lower Crownhaven, and check the Eighteen Gates banners!)"))\n'
        '  end\n'
        'else\n'
        '  # ---- LIVE FESTIVAL BRACKET & CH21 SOVEREIGN FINALE ----\n'
        '  if defined?(Prismfall::Festival)\n'
        '    Prismfall::Festival.start(force: true) if !Prismfall::Festival.active? && !Prismfall::Festival.finished?\n'
        '    st = Prismfall::Festival.current_stage\n'
        '    sid = (st ? st[:id] : nil)\n'
        '    if sid == :R16\n'
        '      opp = Prismfall::Festival.current_opponent_name\n'
        '      pbMessage(_INTL("Altar Stage Herald: DAY 2 — ROUND OF 16! Scheduled opponent: {1} (Level Cap 95, no Bag items).", opp))\n'
        '      if pbConfirmMessage(_INTL("Step onto the Concordance Ring for your Round of 16 match?"))\n'
        '        Prismfall::Festival.set_day(2)\n'
        '        if Prismfall::Festival.next_match\n'
        '          $game_variables[141] = 3 if $game_variables[141].to_i < 3\n'
        '          pbMessage(_INTL("Altar Stage Herald: Victory in the Round of 16! Visit the Festival Grounds and Memorial Garden on Day 3 before the Quarterfinals!"))\n'
        '        end\n'
        '      end\n'
        '    elsif sid == :QF\n'
        '      opp = Prismfall::Festival.current_opponent_name\n'
        '      pbMessage(_INTL("Altar Stage Herald: DAY 4 — QUARTERFINAL! Scheduled opponent: {1} (Level Cap 95, no Bag items).", opp))\n'
        '      if pbConfirmMessage(_INTL("Step onto the Concordance Ring for your Quarterfinal match?"))\n'
        '        Prismfall::Festival.set_day(4)\n'
        '        if Prismfall::Festival.next_match\n'
        '          $game_variables[141] = 6 if $game_variables[141].to_i < 6\n'
        '          pbMessage(_INTL("Altar Stage Herald: Semifinalist! Before Day 6, visit Accord Palace and Basilica Square for the Night of Masques and Valen\'s Audience."))\n'
        '        end\n'
        '      end\n'
        '    elsif sid == :SF\n'
        '      opp = Prismfall::Festival.current_opponent_name\n'
        '      pbMessage(_INTL("Altar Stage Herald: DAY 6 — SEMIFINAL! Scheduled opponent: {1} (Level Cap 95, no Bag items).", opp))\n'
        '      if pbConfirmMessage(_INTL("Step onto the Concordance Ring for the Semifinal against {1}?", opp))\n'
        '        Prismfall::Festival.set_day(6)\n'
        '        if Prismfall::Festival.next_match\n'
        '          $game_variables[114] = 5\n'
        '          $game_variables[141] = 13 if $game_variables[141].to_i < 13\n'
        '          pbMessage(_INTL("Quiet settles across forty thousand seats. Ysolde walks out onto the arena floor holding a sealed envelope: Morwen\'s letter."))\n'
        '          if (pf_cond("flag(:KESTREL_FALLEN)") rescue false)\n'
        '            pbMessage(_INTL("Kestrel has already been carried off by Meridian medics, his hand wrapped in white. Ysolde stands on the floor with the unread letter, then tucks it inside her coat."))\n'
        '          else\n'
        '            pbMessage(_INTL("Kestrel breaks the wax seal right there on the Ring. The arena screens cut away tactfully to the sky."))\n'
        '            pbMessage(_INTL("\\"Kestrel — I didn\'t fail. I chose. Be the kind of Vane that\'s nearest when it matters. I love you more than my seat, more than my name, more than my Plate. — Mum.\\""))\n'
        '            pbMessage(_INTL("\\\\pf[KESTREL,sad]Kestrel: ...Then you take him. Take him for both of us."))\n'
        '          end\n'
        '          $game_variables[141] = 15\n'
        '          $game_variables[102] = 21 if $game_variables[102].to_i < 21\n'
        '          pbMessage(_INTL("CHAPTER 21 — \\"SOVEREIGN\\" BEGINS. Dawn of Day 7 awaits on the Altar Stage. Heal in the Hall of Eighteen Doors before facing Sovereign Valen!"))\n'
        '        end\n'
        '      end\n'
        '    elsif sid == :FINAL\n'
        '      opp = Prismfall::Festival.current_opponent_name\n'
        '      pbMessage(_INTL("Altar Stage Herald: DAY 7 — THE CHAMPIONSHIP FINAL! {1} awaits inside the Concordance Ring (Player Cap 95 vs. Champion Lv 100, :PRISM_ARENA).", opp))\n'
        '      if pbConfirmMessage(_INTL("Begin the Festival Final against {1}?", opp))\n'
        '        $game_variables[102] = 21\n'
        '        Prismfall::Festival.set_day(7)\n'
        '        if (pf_cond("flag(:VALEN_COLLAPSED)") rescue false)\n'
        '          pbMessage(_INTL("Valen lies on a stretcher at the Ring\'s edge. In the centre stands his sworn champion: \\"He asked me to. Last thing he asked.\\""))\n'
        '        else\n'
        '          pbMessage(_INTL("Sovereign Valen stands at the heart of the Ring, no glove at all now, clear crystal climbing to his collarbone."))\n'
        '          pbMessage(_INTL("\\\\pf[VALEN,neutral]Sovereign Valen: Come on, then. Show me there\'s another door."))\n'
        '        end\n'
        '        if Prismfall::Festival.next_match\n'
        '          $game_variables[142] = 1\n'
        '          pbMessage(_INTL("\\\\pf[VALEN,happy]Sovereign Valen: (On one knee, smiling through a ragged breath.) Velmora has a new champion."))\n'
        '          # ---- CORONATION (:ch21_crown) ----\n'
        '          pbMessage(_INTL("Valen lifts the cracked Crown from his brow and approaches the Ring\'s centre while forty thousand rise to their feet."))\n'
        '          pbMessage(_INTL("\\\\pf[VALEN,neutral]Sovereign Valen: (Very quietly.) I\'m sorry. Hold still."))\n'
        '          cc = pbMessage(_INTL("Valen raises the Crown above your head."), [_INTL("Kneel."), _INTL("Stand."), _INTL("Step back.")], 1)\n'
        '          csym = [:kneel, :stand, :step_back][cc] || :stand\n'
        '          pf_choose(:ch21_crown, csym) if defined?(pf_choose)\n'
        '          $game_variables[142] = 2\n'
        '          # ---- THE HIJACK ----\n'
        '          pbMessage(_INTL("THE EIGHTEEN PLATES IN THE RING SCREAM!"))\n'
        '          pfm_cutscene(:HJ_RINGS) if defined?(pfm_cutscene)\n'
        '          pfm_cutscene(:HJ_CRADLE) if defined?(pfm_cutscene)\n'
        '          pfm_cutscene(:HJ_LOCKS) if defined?(pfm_cutscene)\n'
        '          pfm_cutscene(:HJ_CROWN) if defined?(pfm_cutscene)\n'
        '          pfm_cutscene(:HJ_DESCENT) if defined?(pfm_cutscene)\n'
        '          hj = (defined?(Prismfall::Finale) ? Prismfall::Finale.hijacker : :VOSS)\n'
        '          if hj == :AURELIUS\n'
        '            pbMessage(_INTL("\\\\pf[AURELIUS,smug]Gilded King Aurelius: Three hundred years later, and my cradle still opens on cue."))\n'
        '          elsif hj == :QUENT\n'
        '            pbMessage(_INTL("\\\\pf[QUENT,happy]Dr. Quent: Oh, the readings! Oh, Aurelian never let me drive!"))\n'
        '          else\n'
        '            pbMessage(_INTL("\\\\pf[VOSS,neutral]Aurelian Voss: You carried my key through eighteen doors. Let me show you what it opens."))\n'
        '            pbMessage(_INTL("\\\\pf[VOSS,neutral]Aurelian Voss: Stand up. Stand with me. It doesn\'t have to hurt."))\n'
        '          end\n'
        '          hand_res = (defined?(pf_finale_hand) ? pf_finale_hand : :refused)\n'
        '          if hand_res != :concord && hand_res != :game_over\n'
        '            $game_variables[142] = 3\n'
        '            pbMessage(_INTL("Across Velmora, your allies answer — Professor Larch raises her board of eleven lamps!"))\n'
        '            pf_finale_montage(cut: 0.6) if defined?(pf_finale_montage)\n'
        '            $game_variables[142] = 4\n'
        '            pbMessage(_INTL("Directorate officers close in around the cracking Ring! Your partner vaults the barrier beside you — speak again to press the assault!"))\n'
        '          end\n'
        '        end\n'
        '      end\n'
        '    elsif sid == :HIJACK\n'
        '      if $game_variables[142].to_i < 5\n'
        '        pbMessage(_INTL("The Meridian commanders close around the golden cradle! Time to break through together!"))\n'
        '        if pbConfirmMessage(_INTL("Launch the Tag Battle and confront the Engine\'s operator?"))\n'
        '          won_tag = (defined?(pf_finale_tag_battle) ? pf_finale_tag_battle : true)\n'
        '          if won_tag\n'
        '            $game_variables[142] = 5\n'
        '          else\n'
        '            pbMessage(_INTL("Regroup and strike again — your allies are still holding the perimeter!"))\n'
        '          end\n'
        '        end\n'
        '      end\n'
        '      if $game_variables[142].to_i >= 5\n'
        '        pbMessage(_INTL("The path to the golden cradle is open! Confront the Hijacker (Level Cap 100, :PRISM_ARENA)!"))\n'
        '        if pbConfirmMessage(_INTL("Challenge the Hijacker inside the Arbiter Engine?"))\n'
        '          if Prismfall::Festival.next_match\n'
        '            $game_variables[142] = 6\n'
        '            pbMessage(_INTL("The harness sparks — and the operator drives its spike straight into the cradle\'s palm! The sky over Crownhaven splits open like a blinding eye!"))\n'
        '            pfm_cutscene(:CH21_BLEED_SKY) if defined?(pfm_cutscene)\n'
        '            pbMessage(_INTL("Arceus is dragged down through the sky, gold chains snapping from all eighteen pylons onto its wheel. Judgment gathers straight above the cradle!"))\n'
        '            sv = pbMessage(_INTL("Judgment falls toward the harness!"), [_INTL("Shield him with the shard."), _INTL("Let it judge.")], 1)\n'
        '            pf_choose(:ch21_spare_voss, sv == 0 ? :shield : :let_judge) if defined?(pf_choose)\n'
        '            $game_variables[142] = 7\n'
        '            pbMessage(_INTL("Sovereign Valen steps back into the Concordance Ring, puts the cracked Crown on his head, and grips two pylons — flesh hand and glass hand — holding the Bleed back from forty thousand people."))\n'
        '            if $game_switches[227]\n'
        '              pbMessage(_INTL("\\\\pf[ILSA,neutral]Ilsa: (Her hands steady on her father\'s shoulders.) I\'ve got you. Little owl\'s got you."))\n'
        '            end\n'
        '            pbMessage(_INTL("\\\\pf[VALEN,neutral]Sovereign Valen: Go. Free it. I\'ll hold the door. I\'ve had thirty years of practice."))\n'
        '            $game_variables[142] = 8\n'
        '          end\n'
        '        end\n'
        '      end\n'
        '    elsif sid == :ARCEUS\n'
        '      pbMessage(_INTL("TRUE FINALE — ARCEUS! Eighteen golden locks bind the Creator above the Concordance Ring. Every bar tests the Wardens\' consent."))\n'
        '      if pbConfirmMessage(_INTL("Face Arceus and break the Gilded Chain?"))\n'
        '        if Prismfall::Festival.next_match\n'
        '          pf_pylons_sync if defined?(pf_pylons_sync)\n'
        '          $game_switches[159] = true\n'
        '          $game_variables[142] = 9\n'
        '          pbMessage(_INTL("The final lock shatters. The Ring goes quiet."))\n'
        '          pfm_cutscene(:CH21_VALEN_LIGHT) if defined?(pfm_cutscene)\n'
        '          if $game_switches[227]\n'
        '            pbMessage(_INTL("\\\\pf[VALEN,happy]Sovereign Valen: Little owl."))\n'
        '          end\n'
        '          pbMessage(_INTL("\\\\pf[VALEN,happy]Sovereign Valen: \\\\PN."))\n'
        '          pbMessage(_INTL("His crystal becomes pure morning light, and he is gone. The empty Crown rolls across the marble floor and comes to rest."))\n'
        '          $game_variables[142] = 10\n'
        '          pbMessage(_INTL("The colourless splinter lifts out of your chest without pain and meets the Crown\'s shard. The Legend Plate is whole for the first time in three hundred years."))\n'
        '          pbMessage(_INTL("Arceus: Little light. You have carried me far. You may give my heart back, and the rest of me with it — or keep what was borrowed and hold this land quiet."))\n'
        '          pbMessage(_INTL("Arceus: I will not take what is not given. I learned that here."))\n'
        '          opts = [_INTL("\\"Go home. Take them with you.\\""), _INTL("\\"I\'ll keep them. I\'ll keep everyone safe.\\"")]\n'
        '          syms = [:return, :keep]\n'
        '          if (pf_cond("flag(:BORROWED_OPEN)") rescue false)\n'
        '            opts.push(_INTL("(You hesitate.)"))\n'
        '            syms.push(:borrowed)\n'
        '          end\n'
        '          if (pf_cond("flag(:CONCORD_OPEN)") rescue false)\n'
        '            opts.push(_INTL("\\"Stay. Stay and power the world.\\""))\n'
        '            syms.push(:concord)\n'
        '          end\n'
        '          if (pf_cond("flag(:UNMAKE_OPEN)") rescue false)\n'
        '            opts.push(_INTL("\\"No. No more gods.\\""))\n'
        '            syms.push(:unmake)\n'
        '          end\n'
        '          fch = pbMessage(_INTL("Speak your answer to Arceus:"), opts, 1)\n'
        '          fsym = syms[fch] || :return\n'
        '          pf_choose(:ch21_final, fsym) if defined?(pf_choose)\n'
        '          $game_variables[142] = 11\n'
        '          $game_screen.start_tone_change(Tone.new(6, 5, 6, 0), 20) if $game_screen\n'
        '          if defined?(Prismfall) && Prismfall.respond_to?(:trigger_ending)\n'
        '            $game_variables[142] = 12\n'
        '            Prismfall.trigger_ending\n'
        '          else\n'
        '            $game_switches[160] = true\n'
        '            $game_variables[142] = 12\n'
        '          end\n'
        '        end\n'
        '      end\n'
        '    else\n'
        '      pbMessage(_INTL("The Concordance Ring hums softly beneath the Prism Oculus."))\n'
        '    end\n'
        '  end\n'
        'end'
    )


def build_491():
    W, H = 25, 19
    m = CP.CrownhavenHall(W, H, seed=491, wall_pal='Y', floor_pal='Y')
    R_box = m.room_box

    # Grand Colosseum-Cathedral Altar Stage:
    # North Stained-Glass Clerestory Apse (`Pal G`) framing the central Prism Oculus + gleaming white-marble stage!
    R_box(2, 3, 22, 16, FLOOR, 'G', 'Y')
    m.box(11, 17, 13, 18, FLOOR)
    m.plan_cliffs(rows=3)

    # Value-Separated Marble Stage: Bright Ivory Concordance Ring + Warm Ashlar Delegation Galleries
    m.floor_zone(2, 5, 22, 16, 'pave')
    m.floor_zone(5, 5, 19, 15, 'plaza')      # Central White-Marble Concordance Ring!
    m.floor_zone(11, 17, 13, 18, 'plaza')

    # Golden Ring Inlays, Prism Oculus Sunburst Floor Inlay & Royal Entry Runner
    m.gold_inlay(5, 5, 19, 15)
    m.gold_inlay(8, 7, 16, 13)
    m.sun_mosaic(10, 8)                      # Central Prism Oculus Stage Inlay (10..14, 8..12)!
    m.rug('R', 11, 14, 13, 18, medallion=False)
    m.rug('B', 2, 6, 3, 14, medallion=False)   # West Delegation Balcony runner
    m.rug('B', 21, 6, 22, 14, medallion=False) # East Delegation Balcony runner

    # North Stained-Glass Apse & Central Prism Oculus (`mn_oculus`) + Twin Royal Banners
    m.on('mn_oculus', 11, 2)
    for wx in (4, 6, 8, 16, 18, 20):
        m.on('mn_window', wx, 2)
    m.late.append((1, 10, 4, P1('lm_banner_w')))
    m.late.append((1, 14, 4, P1('lm_banner_w')))
    m.on('fw_brazier', 9, 4)
    m.on('fw_brazier', 15, 4)
    m.on('mn_chandelier', 11, 6)
    m.late.append((1, 11, 18, P1('mn_mat')))
    m.late.append((1, 12, 18, P1('mn_mat')))

    # Delegation Galleries along West (x=2..3) & East (x=21..22) framed by marble colonnade dividers (x=4 & x=20)!
    # Clean vertical golden inlay border + stately nr_col gallery pillars (zero horizontal-rail stacking!)
    m.gold_line([(4, ry) for ry in range(6, 15)], kind='v')
    m.gold_line([(20, ry) for ry in range(6, 15)], kind='v')
    for py in (6, 9, 12):
        m.on('nr_col', 4, py)
        m.on('nr_col', 20, py)
    m.late.append((1, 2, 8, P1('mn_chairR_right')))
    m.late.append((1, 2, 12, P1('mn_chairR_right')))
    m.late.append((1, 22, 8, P1('mn_chairR_left')))
    m.late.append((1, 22, 12, P1('mn_chairR_left')))
    m.on('mn_plinth', 22, 5)                 # NE Gallery Balcony Plinth (Arena Stands Glassfall Sliver S630!)

    # 18 Concordance Ring Plate Pylons (`Pylon 1`..`Pylon 18`) ringing the central stage!
    # Clean symmetrical 18-point oval around the central battle floor `(10..14, 8..12)`:
    pylon_coords = [
        # Top arc (6 pylons: 1..6)
        (6, 6), (8, 5), (10, 5), (14, 5), (16, 5), (18, 6),
        # East arc (3 pylons: 7..9)
        (19, 8), (19, 10), (19, 12),
        # Bottom arc (6 pylons: 10..15)
        (18, 14), (16, 15), (14, 15), (10, 15), (8, 15), (6, 14),
        # West arc (3 pylons: 16..18)
        (5, 12), (5, 10), (5, 8),
    ]
    assert len(pylon_coords) == 18
    for px, py in pylon_coords:
        m.on('mn_plinth', px, py)

    # Central Altar of the Blessing Pedestal at North Apex of the Ring `(12, 5)` (solid plinth for Altar / Cradle)
    m.on('lm_cradle_plate', 12, 4)

    E = []
    # Bidirectional South Exit -> 490 Hall of Eighteen Doors (12, 6, 'down')!
    for idx, ex in enumerate((11, 12, 13)):
        E.append({
            'type': 'warp', 'name': f'Exit Altar Stage {idx + 1}', 'at': [ex, 18],
            'to': {'map': 490, 'x': 12, 'y': 6, 'dir': 'down'}, 'se': 'Door enter',
        })

    # 18 Named Concordance Ring Pylons (`Pylon 1`..`Pylon 18`) with self-switch A/B/C/D pages for `018_Crownhaven.rb`!
    for idx, (px, py) in enumerate(pylon_coords):
        num, pname, ptype, warden, _kingdom, _lore = WARDENS_18[idx]
        p_rb = _pylon_inspect_rb(num, pname, ptype, warden)
        E.append({
            'type': 'event',
            'name': f'Pylon {num}',
            'at': [px, py],
            'pages': [
                {'trigger': 'action', 'commands': [{'script': p_rb}]},
                {'cond': {'self': 'A'}, 'trigger': 'action', 'commands': [{'script': p_rb}]},
                {'cond': {'self': 'B'}, 'trigger': 'action', 'commands': [{'script': p_rb}]},
                {'cond': {'self': 'C'}, 'trigger': 'action', 'commands': [{'script': p_rb}]},
                {'cond': {'self': 'D'}, 'trigger': 'action', 'commands': [{'script': p_rb}]},
            ],
        })

    # Central Altar Stage Climax Controller (`Valen` / Festival Stage Arbiter at (12, 7))
    # Named "Valen" so `019_Scenes_Finale.rb` :CH21_VALEN_LIGHT finds him cleanly!
    stage_rb = _finale_stage_controller_rb()
    E.append({
        'type': 'event', 'name': 'Valen', 'at': [12, 7],
        'pages': [
            {'graphic': {'sprite': 'VALEN', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': stage_rb}]},
            {'cond': {'switch': S_POSTGAME}, 'graphic': {'sprite': 'NPC 20', 'dir': 'down'},
             'trigger': 'action', 'commands': [{'script': stage_rb}]},
        ],
    })
    # Also attach the same controller on the glowing Altar Pedestal `(12, 5)` so players can inspect the Altar directly!
    E.append({
        'type': 'event', 'name': 'Altar of the Blessing', 'at': [12, 5],
        'pages': [{'trigger': 'action', 'commands': [{'script': stage_rb}]}],
    })

    # Named Cutscene Staging Anchors for `019_Scenes_Finale.rb` (hidden on page 0 until self-switch A -> 0 over_trigger!)
    for cname, cx, cy, spr in (
        ('Cradle', 12, 10, ''),
        ('Crown', 12, 9, ''),
        ('Ring floor', 12, 11, ''),
        ('Arena ring 1', 8, 8, ''),
        ('Arena ring 2', 16, 8, ''),
        ('Arena ring 3', 12, 12, ''),
        ('Voss', 12, 6, 'VOSS'),
        ('Quent', 13, 6, 'QUENT'),
        ('Aurelius', 11, 6, 'AURELIUS'),
    ):
        pgs = [{'through': True, 'trigger': 'action', 'commands': []}]
        if spr:
            pgs.append({'cond': {'self': 'A'}, 'graphic': {'sprite': spr, 'dir': 'down'},
                        'through': True, 'trigger': 'action', 'commands': []})
        else:
            pgs.append({'cond': {'self': 'A'}, 'through': True, 'trigger': 'action', 'commands': []})
            pgs.append({'cond': {'self': 'B'}, 'through': True, 'trigger': 'action', 'commands': []})
        E.append({'type': 'event', 'name': cname, 'at': [cx, cy], 'pages': pgs})

    # Delegation Galleries — Dignitaries & Spectators overlooking the Concordance Ring!
    E.append(CC._make_npc('Queen Maelis', (2, 7), 'MAELIS', 'right', [
        "\\pf[MAELIS,neutral]Queen Maelis: From the gallery you can see every Plate in the Ring at once. Elowen watches with pride, child.",
    ]))
    E.append(CC._make_npc('Thane Eirik', (2, 10), 'EIRIK', 'right', [
        "\\pf[EIRIK,neutral]Thane Eirik: Forty thousand voices under one glass sky. Fight honestly on that Ring — the whole continent remembers what happens here.",
    ]))
    E.append(CC._make_npc('Elector Kassan', (22, 7), 'KASSAN', 'left', [
        "\\pf[KASSAN,smug]Prince-Elector Kassan: Magnificent acoustics, questionable Meridian steel beneath the marble. Let us see who earns the Boon.",
    ]))
    E.append(CC._make_npc('Envoy Okoro', (22, 10), 'OKORO', 'left', [
        "\\pf[OKORO,neutral]Envoy Okoro: Every match, every gesture, every flicker of the pylons goes into my dispatch for the Concert.",
    ]))
    E.append(CC._make_npc('Pip', (3, 14), 'PIP', 'right', [
        "\\pf[PIP,happy]Pip: Grandpa Bastian lifted me up so I could see all eighteen lights! Go get 'em!",
    ]))

    # Arena Stands Glassfall Sliver (`S630`, canon from `39_SCRIPT_CH20.md` — solid NE gallery plinth `(22, 5)` -> 0 over_trigger!)
    sliver_arena_rb = (
        'if $game_switches[630]\n'
        '  pbMessage(_INTL("The marble ledge in the East Delegation Gallery gleams faintly where the Glassfall Sliver rested."))\n'
        'else\n'
        '  pbMessage(_INTL("Tucked beside the gilded balustrade of the East Gallery: a radiant Glassfall Sliver catching the Prism Oculus light!"))\n'
        '  pbReceiveItem(:STARPIECE)\n'
        '  $game_switches[630] = true\n'
        '  pbMessage(_INTL("You carefully pocket the Arena Stands Glassfall Sliver."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Arena Stands Sliver', 'at': [22, 5],
        'pages': [{'trigger': 'action', 'commands': [{'script': sliver_arena_rb}]}],
    })

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR)
    CP._apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(11, 18), (12, 18), (13, 18)])

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E], 'Map 491 Temple-Arena - Altar Stage')
    CC._verify_map_strict(
        Lr, TID_MANOR, E, start=(12, 17), label='491 Temple-Arena - Altar Stage',
        check_rubric=False, outdoor=False,
        must_be_clear=[(12, 17), (11, 18), (12, 18), (13, 18), (12, 8), (12, 13), (21, 5), (3, 7)],
        max_cut_pct=2.0,
    )

    spec = {
        'id': 491,
        'name': 'Temple-Arena of the Blessing - Altar Stage',
        'parent': 480,
        'bgm': 'Battle Elite',
        'map_audio': {'bgs': ''},
        'tone': [6, 5, 8, 0],
        'metadata': {
            'ShowArea': True,
            'MapPosition': CH_POS,
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    CC._write_spec(
        491, Lr, spec, '491_temple_arena_altar_stage.yaml',
        '# GENERATED by mapgen/layouts/crownhaven_finale.py (Batch 5C-2 Grand v2): 491 Temple-Arena - Altar Stage (25x19, TS 59).\n',
    )
    return Lr


# =================================================================================================
# 3. MAP 492 — ACCORD PALACE - ENTRANCE HALL (25x19, TS 59, Hall of Fame, :GRAND_STAGE)
# =================================================================================================
def build_492():
    W, H = 25, 19
    m = CP.CrownhavenHall(W, H, seed=492, wall_pal='H', floor_pal='H')
    R_box = m.room_box

    # Grand Imperial Royal Reception Vestibule with Elevated North Mezzanine Balcony (TER) & Twin Staircases!
    R_box(3, 2, 21, 7, TER, 'Y', 'Y')        # Elevated White-Marble Royal Mezzanine Balcony
    R_box(2, 8, 22, 16, FLOOR, 'H', 'H')     # Main Crimson-Damask Reception Hall
    m.box(11, 17, 13, 18, FLOOR)             # South Grand Vestibule Portal -> 486 Court of Wardens

    # Twin Grand Marble Staircases ascending from Reception Floor to Royal Mezzanine!
    m.stairs(5, 7, w=3, n=3, c='.')          # West Grand Staircase (x=5..7, y=7..9)
    m.stairs(17, 7, w=3, n=3, c='.')         # East Grand Staircase (x=17..19, y=7..9)
    m.plan_cliffs(rows=3)

    # Rich Value-Separated Flooring: Gleaming Ivory Mezzanine + Warm Marble Reception Hall
    m.floor_zone(3, 2, 21, 7, 'plaza')
    m.floor_zone(2, 10, 22, 16, 'pave')
    m.floor_zone(9, 10, 15, 16, 'plaza')     # Central Royal Sunburst Apron
    m.floor_zone(11, 17, 13, 18, 'plaza')

    # Golden Inlays, Central Sunburst & Royal Twin Carpets
    m.gold_inlay(9, 10, 15, 16)
    m.gold_inlay(8, 4, 16, 6)
    m.sun_mosaic(10, 10)                     # Central Accord Seal Sunburst (10..14, 10..14 — 100% uncut!)
    m.rug('R', 11, 15, 13, 18, medallion=False)
    m.rug('R', 2, 12, 8, 13, medallion=False)   # West Wing Carpet -> 487 Throne Room!
    m.rug('R', 16, 12, 22, 13, medallion=False) # East Wing Carpet -> 488 Gallery of Plates!
    m.rug('B', 9, 5, 15, 6, medallion=False)    # Upper Mezzanine Treaty Runner

    # Clerestory Windows, Tapestry Banners, Armor Stands, Chandelier & Seating Alcoves
    m.on('mn_oculus', 11, 1)
    for wx in (5, 8, 16, 19):
        m.on('mn_window', wx, 1)
    m.late.append((1, 10, 3, P1('lm_banner_w')))
    m.late.append((1, 14, 3, P1('lm_banner_w')))
    m.on('mn_chandelier', 11, 11)

    # Accord Treaty Plaque Pedestal centered on the Elevated North Mezzanine `(12, 4..5)`!
    m.on('lm_cradle_plate', 12, 4)
    m.on('mn_statue', 9, 4)
    m.on('mn_statue', 15, 4)
    m.on('mn_candelabra', 4, 4)
    m.on('mn_candelabra', 20, 4)

    # Main Hall Royal Armor Alcoves, Sofas, Columns & Side-Door Wing Framing!
    m.on('mn_armour', 3, 10)
    m.on('mn_armour', 21, 10)
    m.on('mn_armour', 3, 15)
    m.on('mn_armour', 21, 15)
    m.on('mn_sofa', 6, 15)
    m.on('mn_sofa', 17, 15)
    m.on('nr_col', 9, 10)
    m.on('nr_col', 15, 10)
    m.on('mn_candelabra', 9, 16)
    m.on('mn_candelabra', 15, 16)
    m.late.append((1, 11, 18, P1('mn_mat')))
    m.late.append((1, 12, 18, P1('mn_mat')))
    # Side Wing Door Mats at West (2, 12..13) & East (22, 12..13)
    m.late.append((1, 2, 12, P1('lm_inlay_v')))
    m.late.append((1, 2, 13, P1('lm_inlay_v')))
    m.late.append((1, 22, 12, P1('lm_inlay_v')))
    m.late.append((1, 22, 13, P1('lm_inlay_v')))

    E = []
    # Bidirectional South Exit -> 486 Accord Palace - Court of Wardens `(27, 11, 'down')` (100% verified passable!)
    for idx, ex in enumerate((11, 12, 13)):
        E.append({
            'type': 'warp', 'name': f'Exit Entrance Hall {idx + 1}', 'at': [ex, 18],
            'to': {'map': 486, 'x': 27, 'y': 11, 'dir': 'down'}, 'se': 'Door enter',
        })
    # West Royal Wing Door -> 487 Accord Palace - Sovereign's Throne Room `(16, 32, 'up')` (100% verified open foyer!)
    for idx, wy in enumerate((12, 13)):
        E.append({
            'type': 'warp', 'name': f'West Wing to Throne Room {idx + 1}', 'at': [2, wy],
            'to': {'map': 487, 'x': 16, 'y': 32, 'dir': 'up'}, 'se': 'Door enter',
        })
    # East Royal Wing Door -> 488 Accord Palace - Gallery of Plates `(24, 20, 'up')` (100% verified open foyer!)
    for idx, wy in enumerate((12, 13)):
        E.append({
            'type': 'warp', 'name': f'East Wing to Gallery of Plates {idx + 1}', 'at': [22, wy],
            'to': {'map': 488, 'x': 24, 'y': 20, 'dir': 'up'}, 'se': 'Door enter',
        })

    # Accord Treaty Plaque on solid Mezzanine Pedestal `(12, 5)` -> 0 over_trigger!
    treaty_rb = (
        'pbMessage(_INTL("CHARTER OF THE SEVEN-KINGDOM ACCORD (AF 0) — Inscribed in Aurelian gold:"))\n'
        'pbMessage(_INTL("\\"Under the Peace of Plates, no kingdom shall raise steel within Crownhaven during the seven days of the Festival. All delegations walk equal beneath the Sovereign\'s roof.\\""))\n'
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("A fresh bronze amendment is bolted neatly below: \\"Eighth signatory added, Fallmorn AF 301: the Free Commonwealth of Nadir.\\""))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Accord Treaty Plaque', 'at': [12, 5],
        'pages': [{'trigger': 'action', 'commands': [{'script': treaty_rb}]}],
    })

    # Royal Honor Guard, Banquet Heralds & Palace Steward
    E.append(CC._make_npc('Honor Guard West', (4, 11), 'trainer_WARDGUARD', 'right', [
        "Royal Honor Guard: The West Royal Door leads straight into the Sovereign's Throne Room and private Sanctum.",
    ]))
    E.append(CC._make_npc('Honor Guard East', (20, 11), 'trainer_WARDGUARD', 'left', [
        "Royal Honor Guard: Through the East Royal Door lies the Gallery of Plates, housing all eighteen ceremonial reliquary plinths.",
    ]))
    E.append(CC._make_npc('Banquet Herald', (9, 12), 'NPC 20', 'right', [
        "Banquet Herald: Welcome to the Entrance Hall of Accord Palace! Seven crowns dine beneath these chandeliers during Festival week.",
        "Banquet Herald: Ascend either marble staircase to read the original AF 0 Charter of the Accord on the mezzanine balcony.",
    ]))
    E.append(CC._make_npc('Palace Steward', (14, 14), 'NPC 14', 'left', [
        "Palace Steward: Between Festival matches, delegates trade quiet gossip in these crimson alcoves. Even rival kings obey the Peace of Plates once they step across the threshold.",
    ]))
    E.append(CC._make_npc('Visiting Envoy', (14, 6), 'trainer_GENTLEMAN', 'left', [
        "Visiting Envoy: Look at the workmanship on Princess Maren's charter plaque. Three centuries old, and not a single letter has tarnished.",
    ]))

    # Collectibles
    E.append(CC._visible_item((4, 6), 'EXPCANDYXL', name='Item ExpCandyXL'))
    E.append(CC._hidden_item((20, 6), 'PEARLSTRING', name='Hidden PearlString'))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR)
    CP._apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(11, 18), (12, 18), (13, 18), (2, 12), (2, 13), (22, 12), (22, 13), (20, 6)])
    Lr[2, 6, 20] = 0

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E], 'Map 492 Accord Palace - Entrance Hall')
    CC._verify_map_strict(
        Lr, TID_MANOR, E, start=(12, 17), label='492 Accord Palace - Entrance Hall',
        check_rubric=False, outdoor=False,
        must_be_clear=[(12, 17), (11, 18), (12, 18), (13, 18), (2, 12), (2, 13), (22, 12), (22, 13), (6, 8), (18, 8), (12, 6)],
        max_cut_pct=2.0,
    )

    spec = {
        'id': 492,
        'name': 'Accord Palace - Entrance Hall',
        'parent': 480,
        'bgm': 'Hall of Fame',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [8, 4, 4, 0],
        'metadata': {
            'ShowArea': True,
            'MapPosition': CH_POS,
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    CC._write_spec(
        492, Lr, spec, '492_accord_palace_entrance_hall.yaml',
        '# GENERATED by mapgen/layouts/crownhaven_finale.py (Batch 5C-2 Grand v2): 492 Accord Palace - Entrance Hall (25x19, TS 59).\n',
    )
    return Lr


# =================================================================================================
# 4. MAP 493 — CONCORDANCE SPIRE - LOBBY (BATTLE TOWER) (25x19, TS 59, Hall of Fame, :NONE)
#    Battle Tower Reception (Spire Streak + Full 18-Warden Lv 100 Warden's Gauntlet),
#    Larch & The Postgame Registry Easel Board (`pf_registry_larch`, `pf_registry_board`,
#    `pf_trial_talk(:PG_LARCH_TEA)`), Healing Attendant + PC Terminal, BP Exchange Clerk & Scholar!
# =================================================================================================
def build_493():
    W, H = 25, 19
    m = CP.CrownhavenHall(W, H, seed=493, wall_pal='Y', floor_pal='Y')
    R_box = m.room_box

    # Sleek Ancient White-Marble & Sapphire Archive + Battle Tower Reception Hall:
    R_box(2, 3, 22, 16, FLOOR, 'Y', 'Y')
    m.box(11, 17, 13, 18, FLOOR)
    m.plan_cliffs(rows=3)

    # Value-Separated Flooring: Bright Marble Spire Concourse + Cool Slate Archive Alcoves
    m.floor_zone(2, 5, 22, 16, 'pave')
    m.floor_zone(7, 5, 17, 16, 'plaza')      # Central Spire Grand Concourse
    m.floor_zone(11, 17, 13, 18, 'plaza')

    # Golden Conduits, Central Spire Sunburst & Royal Sapphire Runners (uncut around lm_sun!)
    m.gold_inlay(7, 6, 17, 15)
    m.sun_mosaic(10, 9)                      # Central Concordance Spire Floor Seal (10..14, 9..13 — 100% uncut!)
    m.rug('B', 11, 5, 13, 8, medallion=False)
    m.rug('B', 11, 14, 13, 18, medallion=False)
    m.rug('B', 3, 12, 6, 14, medallion=False)
    m.rug('B', 18, 12, 21, 14, medallion=False)

    # North Grand Spire Elevator -> 494 Concordance Spire Arena!
    _place_north_portal_frame(m, cx=12, style='spire')
    for wx in (4, 7, 17, 20):
        m.on('mn_window', wx, 2)
    m.on('mn_chandelier', 11, 9)
    m.late.append((1, 11, 18, P1('mn_mat')))
    m.late.append((1, 12, 18, P1('mn_mat')))

    # Challenge Reception Desk (West-Center North: x=6..8, y=7)
    m.late.append((1, 6, 7, P1('lm_counter_l')))
    m.late.append((1, 7, 7, P1('lm_counter_m')))
    m.late.append((1, 8, 7, P1('lm_counter_r')))

    # West Healing Attendant Counter & Spire PC Terminal
    m.on('lm_monitors', 2, 10)               # 2x2 Spire PC Terminal (solid at (2..3, 10..11)!)
    m.late.append((1, 3, 13, P1('lm_counter_l')))
    m.late.append((1, 4, 13, P1('lm_counter_m')))
    m.late.append((1, 5, 13, P1('lm_counter_r')))

    # East Archive & Larch's Postgame Registry Easel (`mn_flats` 2x2 easel board at (20..21, 6..7)!)
    m.on('mn_flats', 20, 6)                  # 2x2 Eighteen-Column Registry Easel Board (solid at (20..21, 6..7)!)
    m.on('mn_books2', 17, 5)
    m.on('mn_books2', 3, 5)

    # SE Battle Points (BP) Exchange Desk (`lm_counter_l/m/r` at x=19..21, y=13)
    m.late.append((1, 19, 13, P1('lm_counter_l')))
    m.late.append((1, 20, 13, P1('lm_counter_m')))
    m.late.append((1, 21, 13, P1('lm_counter_r')))

    # Sleek Flanking Spire Columns & Planters
    m.on('nr_col', 8, 15)
    m.on('nr_col', 16, 15)
    m.on('mn_palm', 2, 15)
    m.on('mn_palm', 22, 15)

    E = []
    # Bidirectional South Exit -> 498 Concordance Spire - Exterior `(18, 15, 'down')` (tile south of `lb_spire` door!)
    for idx, ex in enumerate((11, 12, 13)):
        E.append({
            'type': 'warp', 'name': f'Exit Spire Lobby {idx + 1}', 'at': [ex, 18],
            'to': {'map': 498, 'x': 18, 'y': 15, 'dir': 'down'}, 'se': 'Door enter',
        })
    # Bidirectional North Spire Elevator -> 494 Concordance Spire - Arena `(12, 17, 'up')`!
    for idx, nx in enumerate((11, 12, 13)):
        E.append({
            'type': 'warp', 'name': f'Spire Elevator Up {idx + 1}', 'at': [nx, 5],
            'to': {'map': 494, 'x': 12, 'y': 17, 'dir': 'up'}, 'se': 'Door enter',
        })

    # (a) Challenge Reception Desk (Spire Streak Challenge + 18-Warden Gauntlet + Record!)
    spire_menu_rb = (
        'cmds = [_INTL("Spire 3-Bout Streak Challenge"), _INTL("The Warden\'s Gauntlet (18 Wardens)"), _INTL("Check Spire Record"), _INTL("Cancel")]\n'
        'ch = pbMessage(_INTL("Spire Receptionist: Welcome to the Concordance Spire! Current Streak: {1}  |  Best: {2}  |  BP: {3}.", $game_variables[621].to_i, $game_variables[622].to_i, $game_variables[623].to_i), cmds, cmds.length)\n'
        'if ch == 0\n'
        + '\n'.join('  ' + ln for ln in _spire_streak_rb().splitlines()) + '\n'
        'elsif ch == 1\n'
        + '\n'.join('  ' + ln for ln in _warden_gauntlet_rb().splitlines()) + '\n'
        'elsif ch == 2\n'
        '  g_st = ($game_switches[267] ? "CLEARED" : "Unbeaten")\n'
        '  pbMessage(_INTL("CONCORDANCE SPIRE RECORD — Active Streak: {1}  |  All-Time Best: {2}  |  Available BP: {3}  |  Warden\'s Gauntlet: {4}.", $game_variables[621].to_i, $game_variables[622].to_i, $game_variables[623].to_i, g_st))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Spire Receptionist', 'at': [7, 6],
        'pages': [{'graphic': {'sprite': 'NPC 19', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': spire_menu_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Challenge Reception Desk', 'at': [7, 7],
        'pages': [{'trigger': 'action', 'commands': [{'script': spire_menu_rb}]}],
    })

    # (b) Professor Larch (`PG_LARCH_TEA` for T1-3 Bitter Mochi Seal + `pf_registry_larch` Postgame Registry!)
    larch_spire_rb = (
        'if defined?(pf_trial_ready?) && pf_trial_ready?(:PG_LARCH_TEA)\n'
        '  pf_trial_talk(:PG_LARCH_TEA)\n'
        'elsif defined?(pf_registry_larch) && pf_registry_larch\n'
        '  # Registry scene / board handled by Prismfall::Trials::Registry.larch\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,neutral]Professor Larch: The Concordance Spire\'s lobby is nearly finished. Once the Festival ends and the sky settles, I\'m pinning every Warden\'s sightings right onto this easel."))\n'
        '  pbMessage(_INTL("\\\\pf[LARCH,smug]Professor Larch: Dorian wants to call it \'The Grand Tour\'. I\'m calling it the Registry. We\'ll see who wins."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Professor Larch', 'at': [18, 8],
        'pages': [{'graphic': {'sprite': 'LARCH', 'dir': 'left'}, 'trigger': 'action', 'commands': [{'script': larch_spire_rb}]}],
    })

    # (c) The Postgame Registry Easel Board (solid base `(20, 7)` -> `pf_registry_board`!)
    board_rb = (
        'if defined?(pf_registry_board) && pf_registry_board\n'
        '  # Handled by Prismfall::Trials::Registry.board\n'
        'else\n'
        '  pbMessage(_INTL("A tall oak easel ruled into eighteen neat columns — one for every Warden\'s kingdom. Once the Festival concludes, Professor Larch will open the Postgame Registry here."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Postgame Registry Board', 'at': [20, 7],
        'pages': [{'trigger': 'action', 'commands': [{'script': board_rb}]}],
    })

    # (d) Healing Attendant + Spire PC Terminal
    spire_heal_rb = (
        'pbMessage(_INTL("Spire Attendant: Pushing for a longer Battle Spire streak? Let me restore your Pokémon in a flash!"))\n'
        'if pbConfirmMessage(_INTL("Heal your entire party?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMEPlay("Pkmn healing") rescue nil\n'
        '  pbMessage(_INTL("Spire Attendant: Fresh as morning light! Take the northern elevator up to the Spire Arena whenever you\'re ready."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Spire Healing Attendant', 'at': [4, 12],
        'pages': [{'graphic': {'sprite': 'NPC 03', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': spire_heal_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Spire Healing Counter', 'at': [4, 13],
        'pages': [{'trigger': 'action', 'commands': [{'script': spire_heal_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'Spire PC Terminal', 'at': [3, 11],
        'pages': [{'trigger': 'action', 'commands': [{'script': 'pbSEPlay("PC access") rescue nil\npbPokeCenterPC'}]}],
    })

    # (e) BP Exchange Clerk (spends V623 BP — ALL item IDs 100% PBS-verified!)
    bp_rb = (
        'bp = $game_variables[623].to_i\n'
        'prizes = [\n'
        '  [:BOTTLECAP, "Bottle Cap", 25],\n'
        '  [:GOLDBOTTLECAP, "Gold Bottle Cap", 75],\n'
        '  [:ABILITYPATCH, "Ability Patch", 40],\n'
        '  [:ABILITYCAPSULE, "Ability Capsule", 20],\n'
        '  [:PPMAX, "PP Max", 15],\n'
        '  [:CHOICEBAND, "Choice Band", 20],\n'
        '  [:CHOICESPECS, "Choice Specs", 20],\n'
        '  [:CHOICESCARF, "Choice Scarf", 20],\n'
        '  [:EXPERTBELT, "Expert Belt", 20],\n'
        '  [:FOCUSSASH, "Focus Sash", 15],\n'
        '  [:ASSAULTVEST, "Assault Vest", 20],\n'
        '  [:HEAVYDUTYBOOTS, "Heavy-Duty Boots", 20],\n'
        '  [:ADAMANTMINT, "Adamant Mint", 10],\n'
        '  [:MODESTMINT, "Modest Mint", 10],\n'
        '  [:JOLLYMINT, "Jolly Mint", 10],\n'
        '  [:TIMIDMINT, "Timid Mint", 10]\n'
        ']\n'
        'cmds = prizes.map { |_id, nm, cost| _INTL("{1} ({2} BP)", nm, cost) } + [_INTL("Leave")]\n'
        'idx = pbMessage(_INTL("BP Exchange Clerk: Welcome! You hold {1} Spire BP. Trade points for championship gear?", bp), cmds, cmds.length)\n'
        'if idx >= 0 && idx < prizes.length\n'
        '  it, nm, cost = prizes[idx]\n'
        '  if bp < cost\n'
        '    pbMessage(_INTL("BP Exchange Clerk: {1} costs {2} BP, and you have {3} BP. Win Spire Streaks or clear the Warden\'s Gauntlet to earn more!", nm, cost, bp))\n'
        '  elsif pbConfirmMessage(_INTL("Exchange {1} BP for one {2}?", cost, nm))\n'
        '    if pbReceiveItem(it)\n'
        '      $game_variables[623] = bp - cost\n'
        '      pbMessage(_INTL("BP Exchange Clerk: Pleasure doing business! Remaining balance: {1} BP.", $game_variables[623].to_i))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'BP Exchange Clerk', 'at': [20, 12],
        'pages': [{'graphic': {'sprite': 'NPC 20', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': bp_rb}]}],
    })
    E.append({
        'type': 'event', 'name': 'BP Exchange Counter', 'at': [20, 13],
        'pages': [{'trigger': 'action', 'commands': [{'script': bp_rb}]}],
    })

    # (f) Archive Scholar
    E.append(CC._make_npc('Archive Scholar', (4, 7), 'NPC 14', 'down', [
        "Archive Scholar: For three hundred years, this Spire stored every Tuning ledger from Princess Maren onward — the oldest white stone in Crownhaven.",
        "Archive Scholar: Now its upper chamber serves as the Concordance Spire Arena, where Wardens and Challengers test pure skill without Plates or Fields.",
    ]))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR)
    CP._apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(11, 5), (12, 5), (13, 5), (11, 18), (12, 18), (13, 18)])

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E], 'Map 493 Concordance Spire - Lobby')
    CC._verify_map_strict(
        Lr, TID_MANOR, E, start=(12, 17), label='493 Concordance Spire - Lobby',
        check_rubric=False, outdoor=False,
        must_be_clear=[(12, 17), (11, 18), (12, 18), (13, 18), (11, 5), (12, 5), (13, 5), (12, 6), (7, 8), (4, 14), (20, 14), (19, 8)],
        max_cut_pct=2.0,
    )

    spec = {
        'id': 493,
        'name': 'Concordance Spire - Lobby (Battle Tower)',
        'parent': 480,
        'bgm': 'Hall of Fame',
        'map_audio': {'bgm': 'Town - Crownhaven', 'bgs': ''},
        'tone': [4, 6, 10, 0],
        'metadata': {
            'ShowArea': True,
            'MapPosition': CH_POS,
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    CC._write_spec(
        493, Lr, spec, '493_concordance_spire_lobby.yaml',
        '# GENERATED by mapgen/layouts/crownhaven_finale.py (Batch 5C-2 Grand v2): 493 Concordance Spire - Lobby (25x19, TS 59).\n',
    )
    return Lr


# =================================================================================================
# 5. MAP 494 — CONCORDANCE SPIRE - ARENA (25x19, TS 59, Battle Elite, :GRAND_STAGE)
# =================================================================================================
def build_494():
    W, H = 25, 19
    m = CP.CrownhavenHall(W, H, seed=494, wall_pal='Z', floor_pal='T', kit_default='cvZ')
    R_box = m.room_box

    # High-Elevation Obsidian-Prism & Ivory-Marble Spire Championship Battle Floor:
    R_box(2, 3, 22, 16, FLOOR, 'Z', 'T')
    m.box(11, 17, 13, 18, FLOOR)
    m.plan_cliffs(rows=3)

    # High-Contrast Battle Floor: Dark Slate Outer Gallery + Bright Illuminated White-Marble Battle Pad!
    m.floor_zone(2, 5, 22, 16, 'slate')
    m.floor_zone(6, 6, 18, 15, 'plaza')      # Central Spotlight Battle Pad!
    m.floor_zone(11, 17, 13, 18, 'plaza')

    # Golden Arena Lines, Central Sunburst Spotlight Pad & Challenger Carpets
    m.gold_inlay(6, 6, 18, 15)
    m.gold_line([(x, 10) for x in range(7, 18)], kind='h')
    m.sun_mosaic(10, 8)                      # Central Championship Spotlight Pad (10..14, 8..12)!
    m.rug('B', 11, 14, 13, 18, medallion=False)
    m.rug('R', 9, 6, 15, 7, medallion=False) # Challenger Dais Carpet

    # Panoramic High-Elevation Clerestory Windows, Spire Monitors & Spotlights
    m.on('mn_oculus', 11, 2)
    for wx in (4, 7, 17, 20):
        m.on('mn_window', wx, 2)
    m.on('lm_arclamp', 6, 3)
    m.on('lm_arclamp', 18, 3)
    m.on('lm_arclamp', 6, 14)
    m.on('lm_arclamp', 18, 14)
    m.on('lm_monitors', 2, 5)                # West Arena Broadcast Screen
    m.on('lm_monitors', 21, 5)               # East Arena Broadcast Screen
    m.late.append((1, 11, 18, P1('mn_mat')))
    m.late.append((1, 12, 18, P1('mn_mat')))

    # Elevated East & West Spectator Galleries framed by illuminated stadium colonnade dividers (zero railing stacks!)
    for ry in range(8, 14):
        m.late.append((0, 5, ry, P1('lm_strip_v_on')))
        m.late.append((0, 19, ry, P1('lm_strip_v_on')))
    for py in (7, 10, 13):
        m.on('nr_col', 5, py)
        m.on('nr_col', 19, py)
    m.on('mn_bench', 2, 9)
    m.on('mn_bench', 2, 12)
    m.on('mn_bench', 21, 9)
    m.on('mn_bench', 21, 12)
    m.on('fw_brazier', 8, 5)
    m.on('fw_brazier', 16, 5)

    E = []
    # Bidirectional South Elevator Exit -> 493 Concordance Spire - Lobby `(12, 6, 'down')`!
    for idx, ex in enumerate((11, 12, 13)):
        E.append({
            'type': 'warp', 'name': f'Spire Elevator Down {idx + 1}', 'at': [ex, 18],
            'to': {'map': 493, 'x': 12, 'y': 6, 'dir': 'down'}, 'se': 'Door enter',
        })

    # Judge / Announcer on the Challenger Dais (runs Spire Streak, Warden's Gauntlet, or Single Exhibition Bout!)
    judge_rb = (
        'cmds = [_INTL("Spire 3-Bout Streak (+BP)"), _INTL("Warden\'s Gauntlet (All 18 Wardens)"), _INTL("Heal Team on Dais"), _INTL("Step back")]\n'
        'ch = pbMessage(_INTL("Spire Judge: Welcome to the Concordance Spire Apex! Current Streak: {1}  |  Best: {2}  |  BP: {3}. Ready to battle?", $game_variables[621].to_i, $game_variables[622].to_i, $game_variables[623].to_i), cmds, cmds.length)\n'
        'if ch == 0\n'
        + '\n'.join('  ' + ln for ln in _spire_streak_rb().splitlines()) + '\n'
        'elsif ch == 1\n'
        + '\n'.join('  ' + ln for ln in _warden_gauntlet_rb().splitlines()) + '\n'
        'elsif ch == 2\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMEPlay("Pkmn healing") rescue nil\n'
        '  pbMessage(_INTL("Spire Judge: Your Pokémon are fully restored for the spotlight!"))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Spire Judge', 'at': [12, 6],
        'pages': [{'graphic': {'sprite': 'NPC 20', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': judge_rb}]}],
    })

    # Canon Postgame P4 Antechamber Wardens: Dorian (first on the bill) & Sigrun (last on the bill)!
    dorian_rb = (
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("\\\\pf[DORIAN,happy]Dorian: First on the bill again, darling. Some of us are born to open."))\n'
        '  if pbConfirmMessage(_INTL("Spar with Warden Dorian (Lv. 100 Pure Gauntlet team)?"))\n'
        '    setBattleRule("canLose")\n'
        '    setBattleRule("noBagItems")\n'
        '    setBattleRule("field", :NONE) if defined?(FieldEffects)\n'
        '    won = (TrainerBattle.start([:LEADER_DORIAN, "Dorian", 98]) ? true : false)\n'
        '    pbFadeOutIn { $player.heal_party if $player }\n'
        '    if won\n'
        '      $game_variables[623] = $game_variables[623].to_i + 10\n'
        '      pbMessage(_INTL("\\\\pf[DORIAN,happy]Dorian: Standing ovation! (+10 Spire BP)"))\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[DORIAN,happy]Dorian: Testing the spotlight up here before the Festival ends, darling! Once the sky clears, all eighteen of us intend to turn this apex into a proper encore."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Warden Dorian', 'at': [9, 6],
        'pages': [{'graphic': {'sprite': 'DORIAN', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': dorian_rb}]}],
    })

    sigrun_rb = (
        'if $game_switches[160]\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: I\'ll be here. All eighteen of us, in order. No fields, no Plates. Just us and what we taught them."))\n'
        '  if pbConfirmMessage(_INTL("Spar with Warden Sigrun (Lv. 100 Pure Gauntlet team)?"))\n'
        '    setBattleRule("canLose")\n'
        '    setBattleRule("noBagItems")\n'
        '    setBattleRule("field", :NONE) if defined?(FieldEffects)\n'
        '    won = (TrainerBattle.start([:LEADER_SIGRUN, "Sigrun", 98]) ? true : false)\n'
        '    pbFadeOutIn { $player.heal_party if $player }\n'
        '    if won\n'
        '      $game_variables[623] = $game_variables[623].to_i + 15\n'
        '      pbMessage(_INTL("\\\\pf[SIGRUN,happy]Sigrun: Weighed and found worthy. (+15 Spire BP)"))\n'
        '    end\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("\\\\pf[SIGRUN,neutral]Sigrun: Up above the clouds, the wind blows straight across the Spire glass. Return here after Day 7 if you want to measure yourself against all eighteen Wardens."))\n'
        'end'
    )
    E.append({
        'type': 'event', 'name': 'Warden Sigrun', 'at': [15, 6],
        'pages': [{'graphic': {'sprite': 'SIGRUN', 'dir': 'down'}, 'trigger': 'action', 'commands': [{'script': sigrun_rb}]}],
    })

    # Spectator Gallery NPCs
    E.append(CC._make_npc('Spire Spectator W', (3, 10), 'trainer_COOLTRAINER_M', 'right', [
        "Spectator: The view from the Concordance Spire Apex covers the whole Crownhaven caldera — and the battles down on that marble pad are pure championship gold!",
    ]))
    E.append(CC._make_npc('Spire Spectator E', (21, 10), 'trainer_COOLTRAINER_F', 'left', [
        "Spectator: No Field Effects, no Bag items, just six Pokémon against six at Lv. 100. That's the Warden's Gauntlet!",
    ]))
    E.append(CC._visible_item((3, 15), 'PPMAX', name='Item PPMax'))

    m.paint()
    Lr = RC.resolve(m.L, TID_MANOR)
    CP._apply_interior_wall_ao(Lr, TID_MANOR, skip_pts=[(11, 18), (12, 18), (13, 18)])

    PG.guard(Lr, TID_MANOR, [tuple(e['at']) for e in E], 'Map 494 Concordance Spire - Arena')
    CC._verify_map_strict(
        Lr, TID_MANOR, E, start=(12, 17), label='494 Concordance Spire - Arena',
        check_rubric=False, outdoor=False,
        must_be_clear=[(12, 17), (11, 18), (12, 18), (13, 18), (12, 7), (12, 10), (3, 8), (21, 8)],
        max_cut_pct=2.0,
    )

    spec = {
        'id': 494,
        'name': 'Concordance Spire - Arena',
        'parent': 480,
        'bgm': 'Battle Elite',
        'map_audio': {'bgs': ''},
        'tone': [2, 4, 10, 0],
        'metadata': {
            'ShowArea': True,
            'MapPosition': CH_POS,
        },
        'biome': 'interior',
        'tileset': TID_MANOR,
        'events': E,
    }
    CC._write_spec(
        494, Lr, spec, '494_concordance_spire_arena.yaml',
        '# GENERATED by mapgen/layouts/crownhaven_finale.py (Batch 5C-2 Grand v2): 494 Concordance Spire - Arena (25x19, TS 59).\n',
    )
    return Lr


def main():
    print('=== Building Batch 5C-2 (Part A): Crownhaven Finale & Spire Interiors (490, 491, 492, 493, 494) ===')
    build_490()
    build_491()
    build_492()
    build_493()
    build_494()
    print('=== Batch 5C-2 Part A Complete (5/5 strict verified!) ===')


if __name__ == '__main__':
    main()
