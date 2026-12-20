#!/usr/bin/env python3
"""layouts/fernveil_hub.py — Fernveil, the Hidden Village Hub Town (Maps 530 & 531).

Implements the Hub Town specified in design/HUB_TOWN.md and design/FERNVEIL_NINJA_ARC.md:
  - Map 530: Fernveil (38x32, TS 53 PF Rejuv Forest, outdoor canopy sanctuary, Fly Point)
      * Reached from Gossamer Wood (524) via the hidden five-mark bramble path after Gym 2
      * Cedar Job Board + Board Keeper Hana (pf_hub_board / pf_hub_rank)
      * Hollow-Oak Bank + Clerk Old Bram (pf_hub_bank)
      * Pip's Fern Press Juice Bar + Pip (pf_hub_cafe)
      * Twin Canopy Stall + Tilo & Milo (pf_hub_shop)
      * Kaito Dojo Courtyard + Disciple Kenji (Prismfall::KaitoDojos.talk_envoy(530))
      * Fernveil Academy Courtyard + Master Renzo, Genin Kai/Nori/Taro, Kunoichi Mei
      * Illusionist Ren (Part IV Clone Gauntlet anchor) & Chief Haru at the Elder Fern Shrine (Part V)
      * Door to Map 531 Fernveil Pokemon Center
  - Map 531: Fernveil Pokemon Center (22x16, TS 34 Prismfall Interior)
      * Nurse Joy (full heal + pbSetPokemonCenter), PC Terminal (pbPokeCenterPC),
        and Elder Suki (Move Relearner for 1 Heart Scale)

Usage:
    /opt/pyenv/shims/python3 -I mapgen/layouts/fernveil_hub.py
    /opt/pyenv/shims/python3 -I mapgen/build.py 530 531 --no-preview
"""
import os
import sys
import random
import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAY_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, LAY_DIR)

import render as R
from interiorkit import TF
import act1_upper_interiors as UI
from reboot_new_maps import (
    RAW_DIR, TID34, TID53, _stamp_to_L, write_spec_and_raw,
)


def _npc_script(name, at, sprite, d, ruby):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': ruby}],
        }],
    }


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


# ==============================================================================
# MAP 530: FERNVEIL — THE HIDDEN VILLAGE HUB (38x32, TS 53 PF Rejuv Forest)
# ==============================================================================
def build_530():
    W, H = 38, 32
    a524 = np.load(os.path.join(RAW_DIR, '524.npy'))
    L = np.zeros((3, H, W), dtype=np.int32)
    rng = random.Random(53001)

    grass_tiles = [5094, 5095, 5102, 5103]
    path_t = int(a524[0, 2, 44])
    ts53 = R.tilesets()[TID53]
    if (ts53['passages'][path_t] & 0x0f) != 0:
        path_t = 5094
    forest_patch = a524[:, 20:24, 0:4].copy()

    for y in range(H):
        for x in range(W):
            L[0, y, x] = grass_tiles[(x + y + rng.randint(0, 1)) % 4]

    # Carve warm canopy village layout:
    # - South hidden entry lane (x=17..20, y=24..31)
    # - Central Lantern Square (x=6..31, y=14..26)
    # - North Elder Fern Shrine terrace (x=13..24, y=4..14)
    # - North-East Academy Courtyard (x=23..33, y=7..14)
    # - North-West Moss Orchard (x=5..12, y=8..14)
    walk = np.zeros((H, W), dtype=bool)
    walk[25:32, 17:21] = True
    walk[14:27, 6:32] = True
    walk[4:15, 13:25] = True
    walk[7:15, 23:34] = True
    walk[8:15, 5:13] = True

    for y in range(H):
        for x in range(W):
            if not walk[y, x]:
                L[:, y, x] = forest_patch[:, y % 4, x % 4]

    # Packed woodland paths connecting every hub quarter
    for y in range(7, 32):
        for x in (18, 19):
            if walk[y, x]:
                L[0, y, x] = path_t
    for x in range(7, 31):
        for y in (16, 17, 22, 23):
            if walk[y, x]:
                L[0, y, x] = path_t
    for y in range(9, 17):
        for x in (27, 28):
            if walk[y, x]:
                L[0, y, x] = path_t

    # Authentic woodland village dressing (stamps verified on TID53 in build_529)
    _stamp_to_L(L, 'pf_shrine', 17, 4, TID53)     # Elder Fern Shrine at north end
    _stamp_to_L(L, 'gl_lamp', 15, 6, TID53)
    _stamp_to_L(L, 'gl_lamp', 21, 6, TID53)
    _stamp_to_L(L, 'gl_lamp', 16, 25, TID53)
    _stamp_to_L(L, 'gl_lamp', 21, 25, TID53)
    _stamp_to_L(L, 'gl_lamp', 11, 15, TID53)
    _stamp_to_L(L, 'gl_lamp', 26, 15, TID53)
    _stamp_to_L(L, 'hb_crates4', 29, 18, TID53)   # Twin Canopy Stall stock crates
    _stamp_to_L(L, 'hb_barrels', 24, 15, TID53)   # Pip's Fern Press berry casks
    _stamp_to_L(L, 'pf_logbench', 7, 10, TID53)   # Quiet orchard rest bench
    _stamp_to_L(L, 'nt_stump', 12, 24, TID53)
    _stamp_to_L(L, 'nt_log', 23, 25, TID53)
    _stamp_to_L(L, 'nt_bush0', 6, 14, TID53)
    _stamp_to_L(L, 'nt_bush1', 31, 14, TID53)

    # Clear key event & HealingSpot tiles cleanly in case any stamp overlapped
    for cx, cy in ((18, 15), (18, 16), (18, 17), (14, 18), (9, 17),
                   (24, 18), (27, 20), (28, 20), (8, 24), (27, 9), (25, 11),
                   (27, 11), (29, 11), (23, 10), (18, 21), (18, 7), (18, 30), (19, 30)):
        L[1, cy, cx] = 0
        L[2, cy, cx] = 0
    _stamp_to_L(L, 'pf_signpost', 13, 17, TID53)  # Solid Cedar Job Board post at (13, 18)

    # --- 100% Pokémon-Only Fernveil PMD Hub Scripts ---
    veil_enter_rb = (
        'if defined?(PrismfallPMD) && !PrismfallPMD.active?\n'
        '  pf_pmd_enter\n'
        'end'
    )
    veil_exit_rb = (
        'pf_pmd_exit if defined?(PrismfallPMD)\n'
        'pbFadeOutIn { $game_temp.player_new_map_id = 524; $game_temp.player_new_x = 75; $game_temp.player_new_y = 58; $game_temp.player_new_direction = 4; $scene.transfer_player }'
    )
    board_rb = (
        'pbMessage(_INTL("FERNVEIL BOUNTY BOARD — {1}", defined?(PrismfallPMD) ? PrismfallPMD.rank_name : pf_hub_rank))\n'
        'if defined?(PrismfallPMD)\n'
        '  pf_pmd_board\n'
        'else\n'
        '  pf_hub_board\n'
        'end'
    )
    chatot_rb = (
        'pbMessage(_INTL("Chatot: Squawk! Welcome to Fernveil, shinobi! Standing: {1}!", defined?(PrismfallPMD) ? PrismfallPMD.rank_name : pf_hub_rank))\n'
        'if pbConfirmMessage(_INTL("Chatot: Ready to check today\'s Rescue & Fight Bounties?"))\n'
        '  defined?(PrismfallPMD) ? pf_pmd_board : pf_hub_board\n'
        'end'
    )
    duskull_rb = (
        'pbMessage(_INTL("Duskull (Hollow-Oak Bank): Kee-hee-hee! Poké stored in my vault stays safe even if you faint in a dungeon!"))\n'
        'pf_hub_bank'
    )
    spinda_rb = (
        'pbMessage(_INTL("Spinda (Fern Press): Spin-spin! Three berries make one fresh juice—+5 EVs, with a chance of a sparkling +10 EV Rare Drink!"))\n'
        'pf_hub_cafe'
    )
    kecleon_rb = (
        'pbMessage(_INTL("Green Kecleon: Welcome to the Twin Canopy Stall!\\nPurple Kecleon: Higher shinobi ranks unlock rarer supplies!"))\n'
        'pf_hub_shop'
    )
    shiftry_rb = (
        'if defined?(PrismfallPMD)\n'
        '  pf_pmd_shiftry\n'
        'else\n'
        '  pbMessage(_INTL("Elder Shiftry: Stand tall beneath the Veil of Leaves, young shinobi."))\n'
        'end'
    )
    ninjask_rb = (
        'pbMessage(_INTL("Ninjask (Dojo Master): Speed, positioning, and diagonal cuts! Remember: Z swings for 0 PP and reveals hidden traps!"))'
    )
    shedinja_rb = (
        'if $player && $player.badge_count >= 16 && !pfm?(:fv_greninjite_given)\n'
        '  pfm_set(:fv_greninjite_given)\n'
        '  pbReceiveItem(:GRENINJITE) if defined?(GameData::Item) && GameData::Item.exists?(:GRENINJITE)\n'
        '  pbMessage(_INTL("Shedinja: The Veil-Gate remembers sixteen Badges... accept the Shadow-Spirit\'s Greninjite."))\n'
        'elsif $player && $player.badge_count >= 12 && !pfm?(:fv_froakie_given)\n'
        '  pfm_set(:fv_froakie_given)\n'
        '  pbAddPokemon(:FROAKIE, 45) if defined?(pbAddPokemon)\n'
        '  pbMessage(_INTL("Shedinja: Twelve Badges earned across Velmora. A young Froakie steps from the mist to join your human journey."))\n'
        'else\n'
        '  pbMessage(_INTL("Shedinja (Veil-Gate Keeper): Beyond this mist lies Velmora. Return with 12 Badges—and again with 16—for the Veil\'s ancient gift."))\n'
        'end'
    )
    electivire_rb = (
        'pbMessage(_INTL("Electivire (Link Tutor): Need your moves sharp for the next rank? Visit Audino inside the Healing Lodge for Move Reminders and full rest!"))'
    )

    events = [
        # Veil-Gate Entry Trigger (auto-runs Personality Quiz on first step into Fernveil!)
        {'type': 'event', 'name': 'Veil-Gate Entry W', 'at': [18, 30],
         'pages': [{'trigger': 'touch', 'move': 'fixed', 'commands': [{'script': veil_enter_rb}]}]},
        {'type': 'event', 'name': 'Veil-Gate Entry E', 'at': [19, 30],
         'pages': [{'trigger': 'touch', 'move': 'fixed', 'commands': [{'script': veil_enter_rb}]}]},
        # South Hidden Footpath back to Gossamer Wood (524) — restores human sprite cleanly!
        {'type': 'event', 'name': 'Veil-Gate Exit to Gossamer W', 'at': [18, 31],
         'pages': [{'trigger': 'touch', 'move': 'fixed', 'commands': [{'script': veil_exit_rb}]}]},
        {'type': 'event', 'name': 'Veil-Gate Exit to Gossamer E', 'at': [19, 31],
         'pages': [{'trigger': 'touch', 'move': 'fixed', 'commands': [{'script': veil_exit_rb}]}]},
        # Door into Fernveil Healing Lodge (Map 531)
        {'type': 'warp', 'name': 'Fernveil Healing Lodge Door', 'at': [18, 15],
         'to': {'map': 531, 'x': 10, 'y': 14, 'dir': 'up'}, 'se': 'Door enter'},
        _sign('Fernveil Welcome Sign', (16, 26),
              "FERNVEIL — VILLAGE HIDDEN IN THE FOREST (Pokémon Only). South: Veil-Gate · Center: Audino's Lodge & Chatot's Board · North: Elder Shiftry's Shrine."),
        _sign('Healing Lodge Sign', (16, 15),
              "AUDINO'S HEALING LODGE — Full HP/PP Rest, Storage & Electivire Move Reminder."),
        # Cedar Bounty Board + Chatot
        {'type': 'event', 'name': 'Fernveil Job Board', 'at': [13, 18],
         'pages': [{'trigger': 'action', 'move': 'fixed', 'commands': [{'script': board_rb}]}]},
        _npc_script('Chatot (Bounty Board)', (14, 18), 'Followers/CHATOT', 'down', chatot_rb),
        # Hollow-Oak Bank (Duskull)
        _npc_script('Duskull (Hollow-Oak Bank)', (9, 17), 'Followers/DUSKULL', 'right', duskull_rb),
        # Spinda's Fern Press (EV Juice Bar: +5 EV / 20% +10 EV Rare Drink!)
        _npc_script('Spinda (Fern Press)', (24, 18), 'Followers/SPINDA', 'down', spinda_rb),
        # Twin Canopy Stall (Green & Purple Kecleon)
        _npc_script('Green Kecleon', (27, 20), 'Followers/KECLEON', 'left', kecleon_rb),
        _npc_script('Purple Kecleon', (28, 20), 'Followers/KECLEON', 'left', kecleon_rb),
        # Veil-Gate Shrine Keeper (Shedinja — Act IV Froakie @ 12 Badges & Greninjite @ 16 Badges!)
        _npc_script('Shedinja (Veil-Gate Shrine)', (16, 24), 'Followers/SHEDINJA', 'down', shedinja_rb),
        # Shinobi Training Courtyard (Ninjask + young shinobi Pokémon)
        _npc_script('Ninjask (Dojo Master)', (27, 9), 'Followers/NINJASK', 'down', ninjask_rb),
        _npc_script('Nincada (Genin Scout)', (25, 11), 'Followers/NINCADA', 'down',
                    'pbMessage(_INTL("Nincada: Every dungeon floor shifts when you climb the stairs—keep an Escape Orb handy!"))'),
        _npc_script('Seedot (Genin Scout)', (27, 11), 'Followers/SEEDOT', 'down',
                    'pbMessage(_INTL("Seedot: Spinda\'s Fern Press gave my friend a sparkling +10 EV Rare Drink today!"))'),
        _npc_script('Zorua (Genin Scout)', (29, 11), 'Followers/ZORUA', 'down',
                    'pbMessage(_INTL("Zorua: Watch out for Warp Traps and Sticky Traps in deep rooms!"))'),
        _npc_script('Electivire (Link Tutor)', (8, 24), 'Followers/ELECTIVIRE', 'right', electivire_rb),
        # Elder Shiftry (Elder Fern Shrine — D/C/B/A/S Main Quests & 30F Endless Leaf Spire!)
        _npc_script('Elder Shiftry', (18, 7), 'Followers/SHIFTRY', 'down', shiftry_rb),
    ]

    head = {
        '_file': '530_fernveil.yaml',
        'id': 530,
        'name': 'Fernveil',
        'parent': 524,
        'bgm': 'Town - Elowen',
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': 'Gossamer Deepwood', 'bgs_volume': 35},
        'field': 'SILKWOOD',
        'tone': [-12, -4, -10, 8],
        'metadata': {
            'Name': 'Fernveil',
            'Outdoor': True,
            'ShowArea': True,
            'MapPosition': [0, 8, 15],
            'HealingSpot': [530, 18, 17],
            'BattleBack': 'forest',
            'SnapEdges': True,
        },
        'biome': 'forest',
    }
    comment = '# 530: Fernveil — The Hidden Village Hub Town (Job Board, Bank, Juice Bar, Twin Shop, Dojo Envoy, Ninja Arc)\n'
    return write_spec_and_raw(
        L, 530, TID53, head, events, comment, start=(18, 30),
        extra_targets=[
            ('HealingSpot', (18, 17), False),
            ('Healing Lodge Door', (18, 15), False),
            ('Job Board Hana', (14, 18), True),
            ('Bank Bram', (9, 17), True),
            ('Juice Pip', (24, 18), True),
            ('Twin Shop', (27, 20), True),
            ('Dojo Kenji', (8, 24), True),
            ('Master Renzo', (27, 9), True),
            ('Chief Haru', (18, 7), True),
        ],
    )


# ==============================================================================
# MAP 531: FERNVEIL POKEMON CENTER / HEALING LODGE (22x16, TS 34 Interior)
# ==============================================================================
def build_531():
    W, H = 22, 16
    L = np.zeros((3, H, W), dtype=np.int32)

    floor = np.zeros((H, W), dtype=bool)
    floor[4:13, 2:20] = True
    floor[13:15, 9:13] = True

    UI._seam_ts34(L, floor, wall_style='wood', floor_style='wood', wall_rows=2)
    UI._put_9slice(L, UI.SEAMLESS_PARQUET, 2, 4, 19, 12, z=0, mask=floor)
    UI._put_9slice(L, UI.ALPINE_SLATE, 9, 13, 12, 14, z=0, mask=floor)
    UI._put_9slice(L, UI.BROWN_WOVEN_RUG, 7, 7, 14, 11, z=0, mask=floor)

    UI._put_grid(L, UI.SKYLINE_WIN, 4, 2)
    UI._put_grid(L, UI.SKYLINE_WIN, 16, 2)

    for name, x, y in [
        ('bookcase', 2, 2),
        ('shelf_wood', 15, 4),
        ('shelf_wood', 18, 2),
        ('sofa_g', 3, 10),
        ('table_tea', 16, 10),
        ('stool', 15, 11),
    ]:
        if name in TF:
            UI._put_tf(L, name, x, y)

    heal_rb = (
        'pbSetPokemonCenter\n'
        'if pbConfirmMessage(_INTL("Audino: Welcome to the Healing Lodge! Shall I restore your team\'s HP and PP completely?"))\n'
        '  pbSEPlay("Heal party", 85, 100) rescue nil\n'
        '  pbFadeOutIn { pf_pmd_heal if defined?(PrismfallPMD); $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Audino: All rested and sparkling! Safe travels into the dungeons!"))\n'
        'end'
    )
    pc_rb = (
        'pbSEPlay("PC access") rescue nil\n'
        'pbPokeCenterPC'
    )
    electivire_move_rb = (
        'if !$bag.has?(:HEARTSCALE)\n'
        '  pbMessage(_INTL("Electivire (Move Tutor): Bring me a Heart Scale from Chatot\'s Bounties and I\'ll remind your Pokémon of any move it forgot!"))\n'
        'else\n'
        '  if pbConfirmMessage(_INTL("Electivire: Spend one Heart Scale to relearn a forgotten move?"))\n'
        '    pbChoosePokemon(1, 2, proc { |pkmn| !pkmn.egg? && pkmn.respond_to?(:can_relearn_move?) && pkmn.can_relearn_move? })\n'
        '    idx = pbGet(1)\n'
        '    if idx >= 0 && defined?(pbRelearnMoveScreen)\n'
        '      if pbRelearnMoveScreen($player.party[idx])\n'
        '        $bag.remove(:HEARTSCALE)\n'
        '        pbMessage(_INTL("Electivire: Sparks flying! That move is locked back in!"))\n'
        '      end\n'
        '    end\n'
        '  end\n'
        'end'
    )

    events = [
        {'type': 'warp', 'name': 'Exit to Fernveil W', 'at': [10, 14],
         'to': {'map': 530, 'x': 18, 'y': 16, 'dir': 'down'}, 'se': 'Door exit'},
        {'type': 'warp', 'name': 'Exit to Fernveil E', 'at': [11, 14],
         'to': {'map': 530, 'x': 18, 'y': 16, 'dir': 'down'}, 'se': 'Door exit'},
        _npc_script('Audino (Healer)', (10, 5), 'Followers/AUDINO', 'down', heal_rb),
        {'type': 'event', 'name': 'Kangaskhan Storage Chest', 'at': [15, 5],
         'pages': [{'trigger': 'action', 'move': 'fixed',
                    'commands': [{'script': pc_rb}]}]},
        _npc_script('Electivire (Move Reminder)', (5, 6), 'Followers/ELECTIVIRE', 'down', electivire_move_rb),
    ]

    head = {
        '_file': '531_fernveil_pc.yaml',
        'id': 531,
        'name': 'Fernveil - Healing Lodge',
        'parent': 530,
        'bgm': 'Town - Elowen',
        'map_audio': {'bgm': 'Town - Elowen', 'bgs': ''},
        'metadata': {
            'Name': 'Fernveil Healing Lodge',
            'Outdoor': False,
            'ShowArea': False,
            'MapPosition': [0, 8, 15],
            'BattleBack': 'indoor1',
            'SnapEdges': True,
        },
        'biome': 'interior',
    }
    comment = '# 531: Fernveil Healing Lodge (Pokemon Center, PC Storage & Elder Suki Move Relearner)\n'
    return write_spec_and_raw(
        L, 531, TID34, head, events, comment, start=(10, 13),
        allow_void_l0=True,
        extra_targets=[
            ('Healer', (10, 5), True),
            ('PC', (15, 5), True),
            ('Elder Suki', (5, 6), True),
        ],
    )


def main():
    build_530()
    build_531()
    print('fernveil_hub: 530 (Fernveil) & 531 (Healing Lodge) built & BFS-verified!')


if __name__ == '__main__':
    main()
