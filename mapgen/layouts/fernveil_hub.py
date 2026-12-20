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

    # --- Hub Scripts ---
    board_rb = (
        'pbMessage(_INTL("FERNVEIL CEDAR JOB BOARD — {1}", pf_hub_rank))\n'
        'pf_hub_board'
    )
    hana_rb = (
        'pbMessage(_INTL("Board Keeper Hana: Welcome back to Fernveil, \\\\PN! Your standing: {1}", pf_hub_rank))\n'
        'if pbConfirmMessage(_INTL("Hana: Want to look over today\'s rescues, outlaws, and deliveries?"))\n'
        '  pf_hub_board\n'
        'end'
    )
    bram_rb = (
        'pbMessage(_INTL("Old Bram (Hollow-Oak Bank): Money tucked in our oak stays safe even if your team blacks out on the road."))\n'
        'pf_hub_bank'
    )
    pip_rb = (
        'pbMessage(_INTL("Pip (Fern Press): Three berries, one wooden press, and a tonic your Pokémon won\'t forget!"))\n'
        'pf_hub_cafe'
    )
    twin_rb = (
        'pbMessage(_INTL("Tilo: Welcome to the Twin Canopy Stall!\\nMilo: Higher Job Board ranks and more Badges unlock our finest stock!"))\n'
        'pf_hub_shop'
    )
    kenji_rb = (
        'if defined?(Prismfall::KaitoDojos)\n'
        '  Prismfall::KaitoDojos.talk_envoy(530)\n'
        'else\n'
        '  pbMessage(_INTL("Disciple Kenji: Warden Kaito sends his regards from Ironreach. Keep your stance sharp!"))\n'
        'end'
    )
    renzo_rb = (
        'if defined?(Prismfall::CloneGauntlet) && $player && $player.party && $player.party[0]\n'
        '  Prismfall::CloneGauntlet.record(:academy_lead, $player.party[0].species)\n'
        '  Prismfall::CloneGauntlet.record(:academy_badges, $player.badge_count)\n'
        'end\n'
        'pbMessage(_INTL("Master Renzo: Welcome to Fernveil Academy, \\\\PN. Every shinobi who walks under these ferns starts with three spars—Kai, Nori, and Taro."))\n'
        'pbMessage(_INTL("Master Renzo: Remember who led your team onto this ground today. Our illusionists have a habit of testing your memory later."))'
    )
    mei_rb = (
        'if defined?(Prismfall::CloneGauntlet)\n'
        '  Prismfall::CloneGauntlet.record(:partner, "Kunoichi Mei", decoys: ["Genin Kai", "Genin Nori", "Master Renzo", "Chief Haru"])\n'
        'end\n'
        'if $player && $player.badge_count >= 5\n'
        '  pbMessage(_INTL("Kunoichi Mei: Directorate timber-scouts have been sniffing near the Briarwick edge. Stay low, stay sharp, and cover my flank when we move!"))\n'
        'else\n'
        '  pbMessage(_INTL("Kunoichi Mei: Earn five Badges and come back to this courtyard. I\'ll have a real canopy mission ready for the two of us."))\n'
        'end'
    )
    ren_rb = (
        'if $player && $player.badge_count >= 13\n'
        '  if defined?(pf_clone_gauntlet) && GameData::TrainerType.exists?(:NINJA_PHANTOM)\n'
        '    pf_clone_gauntlet(:fernveil_copy, [:NINJA_PHANTOM, "Ren", 0])\n'
        '  else\n'
        '    pbMessage(_INTL("Illusionist Ren: Five shadows, one truth—every copy I cast lies about your own road. Come back when the five-lantern square is lit!"))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Illusionist Ren: Patience, traveller. Four lies and one honest memory take thirteen Badges to read cleanly."))\n'
        'end'
    )
    haru_rb = (
        'if !pfm?(:fv_welcomed)\n'
        '  pfm_set(:fv_welcomed)\n'
        '  pbMessage(_INTL("Chief Haru: You read all five leaf-marks without losing the trail. Welcome to Fernveil, the village hidden beneath Gossamer\'s canopy."))\n'
        '  pbMessage(_INTL("Chief Haru: The Job Board, Hollow-Oak Bank, Fern Press, Twin Stall, and our Healing Lodge are open to you from this hour—and your Flying Pokémon will remember this clearing."))\n'
        'elsif $player && $player.badge_count >= 17\n'
        '  pbMessage(_INTL("Chief Haru: Seventeen Badges and a road longer than most lives. Whenever the succession lantern is lit, I will meet you beneath this shrine."))\n'
        'else\n'
        '  pbMessage(_INTL("Chief Haru: Use Fernveil as your home on the road, \\\\PN. Take jobs from Hana, bank your coin with Bram, and stop by Master Renzo\'s courtyard between Acts."))\n'
        'end'
    )

    events = [
        # South Hidden Footpath back to Gossamer Wood (524)
        {'type': 'warp', 'name': 'Hidden Path to Gossamer Wood W', 'at': [18, 31],
         'to': {'map': 524, 'x': 75, 'y': 58, 'dir': 'left'}, 'se': 'Door exit'},
        {'type': 'warp', 'name': 'Hidden Path to Gossamer Wood E', 'at': [19, 31],
         'to': {'map': 524, 'x': 75, 'y': 58, 'dir': 'left'}, 'se': 'Door exit'},
        # Door into Fernveil Pokemon Center (Map 531)
        {'type': 'warp', 'name': 'Fernveil Healing Lodge Door', 'at': [18, 15],
         'to': {'map': 531, 'x': 10, 'y': 14, 'dir': 'up'}, 'se': 'Door enter'},
        _sign('Fernveil Welcome Sign', (16, 26),
              "FERNVEIL — THE HIDDEN VILLAGE BENEATH THE LEAVES. South: Gossamer Wood · Center: Healing Lodge & Job Board · North: Elder Fern Shrine · East: Shinobi Academy."),
        _sign('Healing Lodge Sign', (16, 15),
              "FERNVEIL HEALING LODGE — Rest, PC Storage & Elder Suki's Move Reminder."),
        # Cedar Job Board + Hana
        {'type': 'event', 'name': 'Fernveil Job Board', 'at': [13, 18],
         'pages': [{'trigger': 'action', 'move': 'fixed',
                    'commands': [{'script': board_rb}]}]},
        _npc_script('Board Keeper Hana', (14, 18), 'NPC 09', 'down', hana_rb),
        # Hollow-Oak Bank (Old Bram)
        _npc_script('Bank Clerk Old Bram', (9, 17), 'NPC 18', 'right', bram_rb),
        # Pip's Fern Press (Juice Bar)
        _npc_script('Pip (Fern Press)', (24, 18), 'NPC 05', 'down', pip_rb),
        # Twin Canopy Stall (Tilo & Milo)
        _npc_script('Shopkeeper Tilo', (27, 20), 'NPC 15', 'left', twin_rb),
        _npc_script('Shopkeeper Milo', (28, 20), 'NPC 16', 'left', twin_rb),
        # Kaito Dojo Envoy (Disciple Kenji)
        _npc_script('Dojo Envoy Kenji', (8, 24), 'NPC 19', 'right', kenji_rb),
        # Academy Courtyard (Master Renzo, 3 Students, Kunoichi Mei)
        _npc_script('Master Renzo', (27, 9), 'NPC 22', 'down', renzo_rb),
        _npc_script('Genin Kai', (25, 11), 'NPC 07', 'down',
                    'pbMessage(_INTL("Genin Kai: First step of the Entrance Test! Speed beats steel if you read the wind first."))'),
        _npc_script('Genin Nori', (27, 11), 'NPC 10', 'down',
                    'pbMessage(_INTL("Genin Nori: Second step! Watch the canopy shadows, not just the ground."))'),
        _npc_script('Genin Taro', (29, 11), 'NPC 14', 'down',
                    'pbMessage(_INTL("Genin Taro: Third step! Master Renzo says no outsider has cleared all three in one go for five years!"))'),
        _npc_script('Kunoichi Mei', (23, 10), 'NPC 13', 'down', mei_rb),
        # Illusionist Ren (Part IV Clone Gauntlet)
        _npc_script('Illusionist Ren', (18, 21), 'NPC 25', 'down', ren_rb),
        # Chief Haru (Elder Fern Shrine)
        _npc_script('Chief Haru', (18, 7), 'NPC 26', 'down', haru_rb),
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
        'if pbConfirmMessage(_INTL("Lodge Healer: Welcome to Fernveil\'s Healing Lodge. Shall I restore your Pokémon to full health?"))\n'
        '  pbSEPlay("Heal party", 85, 100) rescue nil\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Lodge Healer: All rested and ready for the road. Safe travels under the canopy!"))\n'
        'end'
    )
    pc_rb = (
        'pbSEPlay("PC access") rescue nil\n'
        'pbPokeCenterPC'
    )
    suki_rb = (
        'if !$bag.has?(:HEARTSCALE)\n'
        '  pbMessage(_INTL("Elder Suki: Bring me a Heart Scale—Tilo and Milo carry them once you reach Gold Rank on the Job Board—and I can remind any Pokémon of a move it forgot."))\n'
        'else\n'
        '  if pbConfirmMessage(_INTL("Elder Suki: Shall I spend one Heart Scale to remind one of your Pokémon of a forgotten move?"))\n'
        '    pbChoosePokemon(1, 2, proc { |pkmn| !pkmn.egg? && pkmn.respond_to?(:can_relearn_move?) && pkmn.can_relearn_move? })\n'
        '    idx = pbGet(1)\n'
        '    if idx >= 0 && defined?(pbRelearnMoveScreen)\n'
        '      if pbRelearnMoveScreen($player.party[idx])\n'
        '        $bag.remove(:HEARTSCALE)\n'
        '        pbMessage(_INTL("Elder Suki: The old forms never truly fade beneath the ferns."))\n'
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
        _npc_script('Fernveil Healer', (10, 5), 'NPC 02', 'down', heal_rb),
        {'type': 'event', 'name': 'Fernveil PC Terminal', 'at': [15, 5],
         'pages': [{'trigger': 'action', 'move': 'fixed',
                    'commands': [{'script': pc_rb}]}]},
        _npc_script('Elder Suki (Move Relearner)', (5, 6), 'NPC 13', 'down', suki_rb),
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
