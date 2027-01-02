#!/usr/bin/env python3
"""mapgen/layouts/underveil_gym.py — Act IV Batch 4D: Underveil Gym 16 — The Hall of Whispers (4 Maps: 430..433, Warden Nyx).

Nocturnal Lantern-and-Shadow Architecture on Tileset 60 ("PF Rejuv Lumen", `cvZ` dark obsidian vault stone, `:NEW_MOON`):
  - 430 Underveil Gym - Entrance      (23x19, TS 60 cvZ, :NEW_MOON)
      * Shadow-and-lantern vestibule flanked by sunken subterranean chasms (`lm_deep0..5` + `lm_nadir0..2`).
      * Twin dark-stone Warden statues (`lm_statue`), 4 intact blazing braziers (`fw_brazier`), Gym Guide
        (`:NEW_MOON` field tips: Dark/Ghost boosted, Fairy weakened, accuracy shifts, Magical Seed +1 Acc & Focus Energy!),
        Umbreon Lantern-Bearer (`Followers/UMBREON`), Velvet Shadow Rest Bench (full party heal),
        Interactive Teach Shuttered Lantern (`S489`) turning a patrolling Shadow Guard + Nyx's speaking-tube voice
        ("Light is a lie you tell guards, darling."), visible MAGICALSEED, 3-wide south exit (10..12, 18) <-> C420_GYM (420),
        North Portal (11, 4) -> 431!
  - 431 Underveil Gym - Puzzle Room 1 ("Gallery of Shadows", 29x25, TS 60 cvZ, :NEW_MOON)
      * Escalated Lantern-Gaze & Shadow-Bridge Stealth Puzzle over subterranean chasm:
          - 5 Alcove Platforms (S, W, C, E, N) + 5 Planar Guard-Watched Shadow Bridges (G1..G5) +
            4 Shuttered Lanterns (L1=S380, L2=S381, L3=S382, L4=S383) + 3 Shadow Guards on watch pillars!
          - Rules:
              G1 (S<->W): L1==1 or L2==1 or L4==1          G2 (S<->C): L1==0 and (L2==1 or L4==1)
              G3 (W<->E): L2==1 and L3==1                  G4 (C<->E): L3==1 and L4==1
              G5 (E<->N): L1==0 and L2==0 and L3==1 and L4==1
          - Pure-Model Exhaustive BFS Proof over ALL 5*16 = 80 states: proves exact non-trivial optimal path
            opening AND closing shutters (L1 on/off, L2 on/off, L3 on, L4 on), exercising ALL 5 bridges,
            0 bypasses, and 0 soft-locks from every reachable state!
          - 3 Verified [FREE] PBS Gym Trainers (100% open sightlines!):
            [BURGLAR, Tully], [BURGLAR, Latch], [GAMBLER, Jeb]!
          - Informant Crow (live lantern status, 3-tier hints, Reset, S301 Puzzle Skip), visible BLACKGLASSES on N!
  - 432 Underveil Gym - Puzzle Room 2 ("The Vault — Knowledge Moves the Walls", 29x25, TS 60 cvZ, :NEW_MOON)
      * Canonical `GYM_PUZZLES.md` 5-Chamber Shifting-Door Vault Puzzle + Pre-Warden Rest Bench:
          - 5 Chambers: H (South Entry Hall), R1 (West Vault — Dossier A), R2 (East Vault — Dossier B),
            R3 (Central Vault — Dossier C), X (North Pre-Warden Sanctuary).
          - 5 Shifting Doors (`G16_DOOR_1..5` = S480..S484):
              d1 (H<->R1):  1 ^ A ^ B       d2 (H<->R2):  B
              d3 (R2<->R3): 1 (always open) d5 (R1<->R3): 1 ^ A ^ C
              d4 (R3<->X):  A and B and C (opens ONLY when holding all 3 secret dossiers!)
          - Pure-Model Exhaustive BFS Proof over ALL 5*8 = 40 states: proves exact canonical 12-action optimal
            solution (take B -> take A -> take C -> exit X), verifies trap-that-teaches reversibility (taking A
            first seals R1 until put back!), 0 bypasses, and 0 soft-locks from every reachable state!
          - 3 Verified [FREE] PBS Gym Trainers (completing ALL 6 Gym 16 trainers with 100% open sightlines!):
            [ROCKER, Bragi], [LADY, Rosamund], [COOLTRAINER_F, Lucasta]!
          - Pre-Warden Velvet Rest Bench (full party heal!) on North Sanctuary X right before Warden Nyx + visible FULLRESTORE!
  - 433 Underveil Gym - Warden Arena  (23x21, TS 60 cvZ, :NEW_MOON)
      * Monumental Nocturnal New-Moon Battle Stage: obsidian-and-marble lunar battle court (`lm_plaza` + brass
        `lm_inlay_*` crescent trim), sunken subterranean shadow chasms, Elevated 3-Row North Dais with 5-wide stairs
        flanked by twin `lm_statue`s, `lm_pillar`s, gilded `lm_chand`s & 4 intact blazing `fw_brazier`s!
      * Warden Nyx Calloway (`NYX`) + Zoroark (`Followers/ZOROARK`) + Grimmsnarl (`Followers/GRIMMSNARL`):
        canonical Ch17 dialogue -> `Prismfall.gym_battle(16, double: true)` -> Veil Badge (`Prismfall.award_badge(16)`)
        + TM79 Dark Pulse + sets V138 = 4 + directs challenger to Nyx's Moon Market stall for her bargain!
      * East Fast-Return Shadow Lift Pad (19, 15) -> direct shortcut back to 430 Entrance (11, 16, down)!

Run:
    /usr/bin/python3 -I mapgen/layouts/underveil_gym.py
"""
import os
import re
import subprocess
import sys
import tempfile
from collections import deque

import numpy as np
import yaml

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import lumenkit as LK
from cavekit import Cave, FLOOR, TER, MASS
import rkit as K
from rkit import P1, STAMPS
import rcompose as RC
import render as R
import passguard as PG
import depthkit as DK
from terrain import NB2AUTO

RAW_DIR = os.path.join(HERE, 'data', 'raw')
SPEC_DIR = os.path.join(HERE, 'specs')

TID = 60
FIELD = 'NEW_MOON'
UND_POS = [0, 16, 18]

# Canonical Gym 16 Integer Flag IDs (from design/GYM_PUZZLES.md — strictly 380..389 & 480..489, ZERO collisions!)
S_G16_L1 = 380            # 431 Shuttered Lantern 1 (South Entry)
S_G16_L2 = 381            # 431 Shuttered Lantern 2 (West Cloister)
S_G16_L3 = 382            # 431 Shuttered Lantern 3 (Central Shadow Alcove)
S_G16_L4 = 383            # 431 Shuttered Lantern 4 (East Gallery)
S_G16_GALLERY_DONE = 384  # 431 Puzzle Skip / Clear flag

S_G16_D1 = 480            # 432 Vault Door d1 (H <-> R1)
S_G16_D2 = 481            # 432 Vault Door d2 (H <-> R2)
S_G16_D3 = 482            # 432 Vault Door d3 (R2 <-> R3)
S_G16_D4 = 483            # 432 Vault Door d4 (R3 <-> X)
S_G16_D5 = 484            # 432 Vault Door d5 (R1 <-> R3)
S_G16_DOS_A = 485         # 432 Dossier A held (R1: Guard Rotas -> toggles d1, d5)
S_G16_DOS_B = 486         # 432 Dossier B held (R2: Sump Barons' Tithe -> toggles d1, d2)
S_G16_DOS_C = 487         # 432 Dossier C held (R3: UNIMPRINTED-01 -> toggles d4, d5)
S_G16_VAULT_INIT = 488    # 432 1-shot Vault initial open-doors setup (d1, d3, d5)
S_G16_430_DEMO = 489      # 430 Entrance Teach Lantern open

# Map 434 ("The Ledger" Optional Mastery Room) switches & variable (S964..S966 / V966 — 0 repo-wide collisions!)
S_G16_434_L1 = 964        # 434 Vault Shuttered Lantern West (distracts Guard West)
S_G16_434_L2 = 965        # 434 Vault Shuttered Lantern East (distracts Guard East)
S_G16_434_OPEN = 966      # 434 Crossfire Velvet Archway open (L1 && L2)
V_G16_LEDGER = 966        # 434 Dossier sold back (0=none, 1=Rotas/TM, 2=Tithe/Seeds, 3=OwnFile/Lore)

V_G16_CAUGHT = 380        # Hint tier counter (canonical G16_CAUGHT)
V_CH17_STEP = 138         # CH17_STEP (433 sets >= 4 on defeating Warden Nyx)
S_PUZZLE_SKIP = 301       # Core PUZZLE_SKIP mirror

# Verified TS 60 Nocturnal Vault & Lantern Tile IDs
T_LAMP_OFF = P1('lm_lamp')
T_LAMP_ON = P1('lm_lamp_on')
T_SCONCE_OFF = P1('mn_sconce_off')
T_SCONCE_ON = P1('mn_sconce')
T_GATE_SHUT = P1('cv_gate_shut')
T_GATE_OPEN = P1('cv_gate_open')
T_PDOOR_SHUT = P1('lm_pdoor')
T_PDOOR_OPEN = P1('lm_pdoor_open')
T_LATCH_SHUT = P1('lm_latch')
T_LATCH_OPEN = P1('lm_latch_open')
T_GRATE_ON = P1('lm_grate')
T_GRATE_OFF = P1('lm_grate_off')
T_STRIP_H_ON = P1('lm_strip_h_on')
T_STRIP_V_ON = P1('lm_strip_v_on')
T_BOLLARD = P1('lm_bollard')
T_DEEPS = [P1('lm_deep%d' % i) for i in range(6)]
T_NADIR = [P1('lm_nadir%d' % i) for i in range(3)]
T_OBSIDIAN = [P1('Z_f%d' % i) for i in range(4)]
T_SLATE = [P1('T_f%d' % i) for i in range(4)]
T_PLAZA = [P1('lm_plaza0'), P1('lm_plaza1')]
T_PAVE = [P1('lm_pave%d' % i) for i in range(4)]
T_LOW = [P1('lm_low%d' % i) for i in range(4)]


# =================================================================================================
# PURE-MODEL MATHEMATICAL BFS PROOFS (431 Gallery of Shadows & 432 The Vault)
# =================================================================================================
def prove_431_bfs():
    """Exhaustive pure-model BFS over ALL 5*16 = 80 states of Room 431 (Gallery of Shadows).
    Zones: 0=S (South Entry), 1=W (West Cloister), 2=C (Central Alcove), 3=E (East Gallery), 4=N (North Vault Landing).
    Proves:
      1) Non-trivial shortest path from (S, 0,0,0,0) to N using ALL 4 lanterns (opening AND closing L1 & L2!) & ALL 5 bridges.
      2) 0 bypasses (cannot reach N unless L1=0, L2=0, L3=1, L4=1; cannot reach E without first lighting L1 & L2).
      3) 0 soft-locks: EVERY SINGLE reachable state has a valid path to N!
    """
    def bridges_open(l1, l2, l3, l4):
        edges = []
        if l1 or l2 or l4:
            edges.append(('G1', 0, 1))
        if (not l1) and (l2 or l4):
            edges.append(('G2', 0, 2))
        if l2 and l3:
            edges.append(('G3', 1, 3))
        if l3 and l4:
            edges.append(('G4', 2, 3))
        if (not l1) and (not l2) and l3 and l4:
            edges.append(('G5', 3, 4))
        return edges

    def neighbors(st):
        z, l1, l2, l3, l4 = st
        out = []
        for gname, u, v in bridges_open(l1, l2, l3, l4):
            if z == u:
                out.append((f'cross_{gname}({u}->{v})', (v, l1, l2, l3, l4)))
            elif z == v:
                out.append((f'cross_{gname}({v}->{u})', (u, l1, l2, l3, l4)))
        if z == 0:
            out.append(('toggle_L1', (z, 1 - l1, l2, l3, l4)))
        elif z == 1:
            out.append(('toggle_L2', (z, l1, 1 - l2, l3, l4)))
        elif z == 2:
            out.append(('toggle_L3', (z, l1, l2, 1 - l3, l4)))
        elif z == 3:
            out.append(('toggle_L4', (z, l1, l2, l3, 1 - l4)))
        return out

    start = (0, 0, 0, 0, 0)
    q = deque([start])
    parent = {start: (None, None)}
    first_goal = None
    while q:
        st = q.popleft()
        if st[0] == 4 and first_goal is None:
            first_goal = st
        for act, nxt in neighbors(st):
            if nxt not in parent:
                parent[nxt] = (st, act)
                q.append(nxt)

    assert first_goal is not None, '431 BFS FAIL: Goal N unreachable!'
    path = []
    cur = first_goal
    while cur != start:
        prev, act = parent[cur]
        path.append(act)
        cur = prev
    path.reverse()

    joined = ' '.join(path)
    for req in ('G1', 'G2', 'G3', 'G4', 'G5', 'toggle_L1', 'toggle_L2', 'toggle_L3', 'toggle_L4'):
        assert req in joined, f'431 BFS FAIL: shortest path bypassed {req}! path={path}'
    assert path.count('toggle_L1') >= 2, f'431 BFS FAIL: L1 must be opened then closed! path={path}'
    assert path.count('toggle_L2') >= 2, f'431 BFS FAIL: L2 must be opened then closed! path={path}'

    # Reverse-BFS from ALL goal states (z == 4) to prove 0 soft-locks from EVERY reachable state!
    all_reachable = set(parent.keys())
    rev = {st: [] for st in all_reachable}
    for st in all_reachable:
        for _, nxt in neighbors(st):
            if nxt in rev:
                rev[nxt].append(st)
    can_win = {st for st in all_reachable if st[0] == 4}
    rq = deque(can_win)
    while rq:
        st = rq.popleft()
        for prev in rev[st]:
            if prev not in can_win:
                can_win.add(prev)
                rq.append(prev)
    softlocks = all_reachable - can_win
    assert not softlocks, f'431 BFS FAIL: {len(softlocks)} soft-lock states found: {list(softlocks)[:5]}'

    print(f'  [BFS PROOF] Map 431 Gallery of Shadows: {len(all_reachable)}/80 reachable states, 0 bypasses, 0 soft-locks, '
          f'exact {len(path)}-action optimal solution using L1..L4 (open & close!) + G1..G5!')
    print(f'              Optimal path: {" -> ".join(path)}')
    return path


def prove_432_bfs():
    """Exhaustive pure-model BFS over ALL 5*8 = 40 states of Room 432 (The Vault — Knowledge Moves the Walls).
    Canonical `GYM_PUZZLES.md` model:
      Rooms: 0=H (Hall), 1=R1 (Dossier A), 2=R2 (Dossier B), 3=R3 (Dossier C), 4=X (Exit Sanctuary).
      Doors: d1(H<->R1) = 1^A^B, d2(H<->R2) = B, d3(R2<->R3) = 1, d5(R1<->R3) = 1^A^C, d4(R3<->X) = A&B&C.
    Proves:
      1) Exact canonical 12-action optimal solution: H->R1->R3->R2->take B->R3->R1->take A->H->R2->R3->take C->X!
      2) Trap-that-teaches verified: taking A first seals R1 (d1=0, d5=0), and returning A restores escape cleanly!
      3) 0 bypasses (cannot reach X without A=1, B=1, C=1).
      4) 0 soft-locks: EVERY SINGLE reachable state has a valid path to X!
    """
    def doors_open(a, b, c):
        edges = []
        if (1 ^ a ^ b) == 1:
            edges.append(('d1', 0, 1))
        if b == 1:
            edges.append(('d2', 0, 2))
        edges.append(('d3', 2, 3))
        if (1 ^ a ^ c) == 1:
            edges.append(('d5', 1, 3))
        if a and b and c:
            edges.append(('d4', 3, 4))
        return edges

    def neighbors(st):
        r, a, b, c = st
        out = []
        for dname, u, v in doors_open(a, b, c):
            if r == u:
                out.append((f'{dname}({u}->{v})', (v, a, b, c)))
            elif r == v:
                out.append((f'{dname}({v}->{u})', (u, a, b, c)))
        if r == 1:
            out.append(('take_A' if a == 0 else 'return_A', (r, 1 - a, b, c)))
        elif r == 2:
            out.append(('take_B' if b == 0 else 'return_B', (r, a, 1 - b, c)))
        elif r == 3:
            out.append(('take_C' if c == 0 else 'return_C', (r, a, b, 1 - c)))
        return out

    start = (0, 0, 0, 0)
    q = deque([start])
    parent = {start: (None, None)}
    first_goal = None
    while q:
        st = q.popleft()
        if st[0] == 4 and first_goal is None:
            first_goal = st
        for act, nxt in neighbors(st):
            if nxt not in parent:
                parent[nxt] = (st, act)
                q.append(nxt)

    assert first_goal is not None, '432 BFS FAIL: Goal X unreachable!'
    assert first_goal == (4, 1, 1, 1), f'432 BFS FAIL: Reached X without all 3 dossiers: {first_goal}'

    path = []
    cur = first_goal
    while cur != start:
        prev, act = parent[cur]
        path.append(act)
        cur = prev
    path.reverse()
    assert len(path) == 12, f'432 BFS FAIL: Expected canonical 12-action path, got {len(path)}: {path}'

    # Verify the trap-that-teaches (taking A first at (1, 1, 0, 0) seals R1 doors d1 & d5, yet return_A frees it!)
    trap_edges = [d for d, u, v in doors_open(1, 0, 0) if 1 in (u, v)]
    assert trap_edges == [], f'432 BFS FAIL: Expected R1 sealed when taking A first, got open {trap_edges}'

    # Verify 0 bypasses: NO reachable state at X has fewer than 3 dossiers
    for st in parent:
        if st[0] == 4:
            assert st[1] == 1 and st[2] == 1 and st[3] == 1, f'432 BFS FAIL: Bypass at {st}'

    # Reverse-BFS from ALL goal states to prove 0 soft-locks from EVERY reachable state!
    all_reachable = set(parent.keys())
    rev = {st: [] for st in all_reachable}
    for st in all_reachable:
        for _, nxt in neighbors(st):
            if nxt in rev:
                rev[nxt].append(st)
    can_win = {st for st in all_reachable if st[0] == 4}
    rq = deque(can_win)
    while rq:
        st = rq.popleft()
        for prev in rev[st]:
            if prev not in can_win:
                can_win.add(prev)
                rq.append(prev)
    softlocks = all_reachable - can_win
    assert not softlocks, f'432 BFS FAIL: {len(softlocks)} soft-lock states found: {list(softlocks)[:5]}'

    print(f'  [BFS PROOF] Map 432 The Vault: {len(all_reachable)}/40 reachable states, 0 bypasses, 0 soft-locks, '
          f'EXACT canonical {len(path)}-action optimal solution!')
    print(f'              Optimal path: {" -> ".join(path)}')
    return path


# =================================================================================================
# Shared Nocturnal Vault Gym Architecture & Strict Anti-P0 Verifier
# =================================================================================================
def _new_shadow_hall(W, H, seed):
    m = Cave(W, H, 'Z', seed=seed, pool='Cave Pool', tid=TID)
    m.STAIRS = LK.STAIRS_LM or (P1('st_stair_l'), P1('st_stair_m'), P1('st_stair_r'))
    m.kit = {TER: 'lmw', FLOOR: 'cvZ', MASS: 'cvZ', 'default': 'cvZ'}
    return m


def _put_over(m, name, x, y, solid=True):
    st = STAMPS[name]
    for dy in range(st['h']):
        for dx in range(st['w']):
            xx, yy = x + dx, y + dy
            if not m.inb(xx, yy):
                continue
            for sz in (1, 2):
                t = int(st['layers'][sz][dy][dx])
                if t:
                    m.over.append((sz, xx, yy, t))
            if solid:
                m.taken[yy, xx] = True


def _place_brazier(m, bx, by, braziers):
    st = STAMPS['fw_brazier']['layers']
    m.over.append((2, bx, by, int(st[2][0][0])))
    m.over.append((1, bx, by + 1, int(st[1][1][0])))
    m.taken[by + 1, bx] = True
    braziers.append((bx, by))


def _paint_abyss_chasm(m, mask, seed=0):
    """Paint sunken nocturnal shadow chasm with tarnished stone rim and deep abyssal tiles."""
    H, W = m.H, m.W
    for y in range(H):
        for x in range(W):
            if not mask[y, x]:
                continue
            if y > 0 and not mask[y - 1, x]:
                m.L[0, y, x] = P1('qy_f1m0')
            elif y > 1 and not mask[y - 2, x]:
                m.L[0, y, x] = T_NADIR[(x * 7 + y * 5 + seed) % 3]
            else:
                m.L[0, y, x] = T_DEEPS[(x * 5 + y * 3 + seed) % 6]
            m.L[1, y, x] = 0
            m.L[2, y, x] = 0
            m.taken[y, x] = True


def _make_npc(name, at, sprite, d, lines, step_anime=False):
    return {
        'type': 'event',
        'name': name,
        'at': list(at),
        'pages': [{
            'graphic': {'sprite': sprite, 'dir': d},
            'trigger': 'action',
            'move': 'fixed',
            'step_anime': step_anime,
            'commands': list(lines),
        }],
    }


def _trainer(at, ttype, name, d, intro, after, sight=3):
    return {
        'type': 'trainer',
        'name': f'Trainer({sight})',
        'at': list(at),
        'sight': sight,
        'dir': d,
        'sprite': 'trainer_' + ttype,
        'trainer': [ttype, name],
        'intro': intro,
        'after': after,
        'rules': [f'setBattleRule("field", :{FIELD})'],
    }


def _sign(name, at, text):
    return {'type': 'sign', 'name': name, 'at': list(at), 'post': False, 'text': text}


def _visible_item(at, item_id, name='Item'):
    return {'type': 'item', 'name': name, 'at': list(at), 'item': item_id, 'hidden': False}


def _check_ruby_syntax(events, label):
    scripts = []

    def _walk(cmds):
        for c in cmds or []:
            if isinstance(c, dict):
                if 'script' in c:
                    scripts.append(c['script'])
                for k in ('then', 'else'):
                    if k in c:
                        _walk(c[k])
                for ch in c.get('choices', []) or []:
                    if isinstance(ch, dict):
                        _walk(ch.get('commands'))

    for e in events:
        if e.get('type') == 'event':
            for pg in e.get('pages') or []:
                _walk(pg.get('commands'))

    for idx, sc in enumerate(scripts):
        assert 'pbShake' not in sc, f'{label} script #{idx} uses forbidden pbShake!'
        for m_fade in re.finditer(r'pbFadeOutIn\s*(?:\{([^}]*)\}|do\b([\s\S]*?)\bend\b)', sc):
            body = m_fade.group(1) or m_fade.group(2) or ''
            assert 'pbMessage' not in body, f'{label} script #{idx} wraps pbMessage inside pbFadeOutIn!'
        for line in sc.splitlines():
            s = line.strip()
            assert not re.match(r'^return\b', s), f'{label} script #{idx} has bare return: {s!r}'
        with tempfile.NamedTemporaryFile('w', suffix='.rb', delete=False) as tf:
            tf.write(sc + '\n')
            tp = tf.name
        try:
            res = subprocess.run(['ruby', '-c', tp], capture_output=True, text=True)
            assert res.returncode == 0, f'{label} script #{idx} ruby -c FAIL:\n{res.stderr}\n---\n{sc}'
        finally:
            os.unlink(tp)


def _fix_autotiles_single_layer(Lr):
    Z, H, W = Lr.shape
    for z in range(Z):
        layer = Lr[z]
        auto_mask = (layer >= 48) & (layer < 384)
        if not auto_mask.any():
            continue
        for slot in np.unique(layer[auto_mask] // 48):
            m = (layer >= slot * 48) & (layer < (slot + 1) * 48)
            pad = np.pad(m, 1, constant_values=True)
            for y, x in np.argwhere(m):
                b = 0
                for dx, dy, bit in ((0, -1, 1), (1, -1, 2), (1, 0, 4), (1, 1, 8),
                                    (0, 1, 16), (-1, 1, 32), (-1, 0, 64), (-1, -1, 128)):
                    if pad[y + 1 + dy, x + 1 + dx]:
                        b |= bit
                Lr[z, y, x] = int(slot * 48 + NB2AUTO[b])


def _verify_gym_map(Lr, events, start, label, braziers, must_be_clear=(), seal_chasm_mask=None):
    import build as B
    ts = R.tilesets()[TID]
    Z, H, W = Lr.shape
    assert (Lr[0] > 0).all(), f'{label}: void L0 cell!'
    assert (Lr >= 0).all() and (Lr < len(ts['passages'])).all(), f'{label}: OOB tile ID!'

    # Seal abyssal chasm cells with invisible blocker on L2 so 0% stray passable tiles exist in chasms!
    if seal_chasm_mask is not None:
        blk = PG.blocker(ts)
        for y in range(H):
            for x in range(W):
                if seal_chasm_mask[y, x] and B.cell_passable(Lr, ts, x, y):
                    Lr[2, y, x] = blk

    # ZERO tag==12 slippery ice tiles, ZERO pf_glow tiles
    ice_hits = [
        (z, x, y, int(Lr[z, y, x]))
        for z in range(Z) for y in range(H) for x in range(W)
        if int(Lr[z, y, x]) > 0 and ts['terrain_tags'][int(Lr[z, y, x])] == 12
    ]
    assert not ice_hits, f'{label}: unintended tag==12 ice tiles: {ice_hits[:4]}'
    glow_tids = {int(t) for t in RC.resolve(np.array(STAMPS['pf_glow']['layers'], dtype=np.int32), TID).flatten() if t > 0}
    assert not np.isin(Lr, list(glow_tids)).any(), f'{label}: forbidden pf_glow detected!'

    # Braziers intact
    br_ref = RC.resolve(np.array(STAMPS['fw_brazier']['layers'], dtype=np.int32), TID)
    flame_tid = int(br_ref[2, 0, 0])
    base_tid = int(br_ref[1, 1, 0])
    for bx, by in braziers:
        assert int(Lr[2, by, bx]) == flame_tid, f'{label}: brazier flame damaged at ({bx},{by})!'
        assert int(Lr[1, by + 1, bx]) == base_tid, f'{label}: brazier base damaged at ({bx},{by+1})!'

    # Duplicate coords & passguard
    seen = {}
    for e in events:
        pt = tuple(e['at'])
        assert pt not in seen, f'{label}: duplicate event at {pt}: {seen[pt]} vs {e.get("name")}'
        seen[pt] = e.get('name') or e.get('type')
    PG.guard(Lr, TID, [tuple(e['at']) for e in events] + list(must_be_clear), label)

    # Anti-P0: ZERO over_trigger? traps!
    for e in events:
        ax, ay = int(e['at'][0]), int(e['at'][1])
        if e.get('type') == 'sign':
            assert not B.cell_passable(Lr, ts, ax, ay), f'{label}: sign {e.get("name")} on passable tile ({ax},{ay})!'
        elif e.get('type') == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            g = pg0.get('graphic') or {}
            has_gfx = bool(g.get('sprite') or g.get('tile'))
            if pg0.get('trigger', 'action') == 'action' and not has_gfx and not pg0.get('through'):
                assert not B.cell_passable(Lr, ts, ax, ay), f'{label}: no-gfx action event {e.get("name")} on passable ({ax},{ay})!'

    # Must-be-clear walkable cells
    for cx, cy in must_be_clear:
        assert B.cell_passable(Lr, ts, cx, cy), f'{label}: required clear tile ({cx},{cy}) is blocked!'

    # Static terrain connectivity (ignoring dynamic bridge/door events so we verify every platform/room connects cleanly!)
    solid_static = set()
    for e in events:
        if e.get('type') in ('trainer', 'item'):
            if not e.get('hidden'):
                solid_static.add(tuple(e['at']))
        elif e.get('type') == 'event':
            pg0 = (e.get('pages') or [{}])[0]
            g = pg0.get('graphic') or {}
            # Dynamic bridges/doors become passable when toggled — do not treat them as static walls
            nm = (e.get('name') or '')
            if nm.startswith(('Gate_', 'Door_', 'TeachGate')):
                continue
            if (g.get('sprite') or g.get('tile')) and not pg0.get('through'):
                solid_static.add(tuple(e['at']))

    # Trainer sightlines unobstructed
    dvec = {'down': (0, 1), 'up': (0, -1), 'left': (-1, 0), 'right': (1, 0)}
    for e in events:
        if e.get('type') == 'trainer':
            tx, ty = int(e['at'][0]), int(e['at'][1])
            dx, dy = dvec[e['dir']]
            for step in range(1, int(e.get('sight', 3)) + 1):
                nx, ny = tx + dx * step, ty + dy * step
                assert 0 <= nx < W and 0 <= ny < H and B.cell_passable(Lr, ts, nx, ny) and (nx, ny) not in solid_static, \
                    f'{label}: Trainer {e["trainer"]} sightline blocked at ({nx},{ny}) step={step}!'

    # Reachability flood-fill from start
    q = deque([start])
    vis = {start}
    while q:
        x, y = q.popleft()
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in vis and (nx, ny) not in solid_static:
                if B.cell_passable(Lr, ts, nx, ny):
                    vis.add((nx, ny))
                    q.append((nx, ny))

    # Every event reachable (on tile or adjacent for solid events)
    for e in events:
        ax, ay = int(e['at'][0]), int(e['at'][1])
        et = e.get('type')
        if et == 'event' and ((e.get('pages') or [{}])[0].get('trigger') == 'autorun'):
            continue
        if (ax, ay) in vis:
            continue
        if any((ax + dx, ay + dy) in vis for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))):
            continue
        raise AssertionError(f'{label}: event {e.get("name")} at ({ax},{ay}) is UNREACHABLE!')

    all_pass = sum(1 for y in range(H) for x in range(W) if B.cell_passable(Lr, ts, x, y) and (x, y) not in solid_static)
    cut_pct = (all_pass - len(vis)) / max(1, all_pass) * 100.0
    assert cut_pct <= 1.0, f'{label}: cut_pct={cut_pct:.2f}% > 1.0% (vis={len(vis)}/{all_pass})!'

    _check_ruby_syntax(events, label)
    print(f'  [STRICT OK] {label}: {W}x{H}, vis={len(vis)}/{all_pass} (cut={cut_pct:.2f}%), 0 over_trigger, 0 passguard, 0 ruby errors!')


def _write_gym_spec(mid, Lr, spec, filename, header):
    os.makedirs(RAW_DIR, exist_ok=True)
    os.makedirs(SPEC_DIR, exist_ok=True)
    np.save(os.path.join(RAW_DIR, f'{mid:03d}.npy'), Lr.astype(np.int16))
    spec = dict(spec)
    spec['raw'] = f'data/raw/{mid:03d}.npy'
    with open(os.path.join(SPEC_DIR, filename), 'w', encoding='utf-8') as f:
        f.write(header)
        f.write(yaml.safe_dump(spec, sort_keys=False, default_flow_style=None, width=160, allow_unicode=True))
    print(f'Wrote specs/{filename} and data/raw/{mid:03d}.npy ({Lr.shape[2]}x{Lr.shape[1]})')


def _resolve_tile(vtid):
    return int(RC.resolve(np.array([[[vtid]]], dtype=np.int32), TID)[0, 0, 0])


# =================================================================================================
# 1. MAP 430 — UNDERVEIL GYM - ENTRANCE ("Shadow & Lantern Vestibule", 23x19, TS 60 cvZ, :NEW_MOON)
# =================================================================================================
def build_430():
    W, H = 23, 19
    m = _new_shadow_hall(W, H, seed=430)

    # Grand nocturnal vestibule with twin sunken shadow chasms and north teach aisle!
    # m.box starts at y=2 so 3-row north cliff occupies y=1..3, leaving y=4..16 100% walkable!
    m.box(2, 2, 20, 16, FLOOR, '.')
    m.box(9, 16, 13, 17, FLOOR, '.')
    m.box(10, 17, 12, 18, FLOOR, '.')   # 3-wide south exit vestibule
    m.plan_cliffs(rows=3)

    # Twin sunken shadow chasms flanking the central lantern runner (x=4..6, y=6..12 & x=16..18, y=6..12)
    chasm = np.zeros((H, W), dtype=bool)
    chasm[6:12, 4:7] = True
    chasm[6:12, 16:19] = True

    E = []
    braziers = []

    # 3-wide south exit (10..12, 18) <-> C420_GYM (420 Underveil - Lantern Tiers!)
    for sx in (10, 11, 12):
        E.append({'type': 'exit', 'name': f'Exit Gym 16 {sx}', 'at': [sx, 18], 'link': 'C420_GYM', 'arrive': [11, 17, 'up']})

    # North Portal (11, 4) -> 431 Gallery of Shadows
    E.append({
        'type': 'warp',
        'name': 'Portal to Gallery of Shadows (431)',
        'at': [11, 4],
        'to': {'map': 431, 'x': 14, 'y': 22, 'dir': 'up'},
        'se': 'Door enter',
    })

    # Gym Guide (:NEW_MOON Field strategy tips!) & Umbreon Lantern-Bearer
    E.append(_make_npc('Gym Guide', (9, 14), 'NPC 21', 'right', [
        "Gym Guide: Yo, champ in the making! Welcome to Underveil's Hall of Whispers — Warden Nyx Calloway's Dark-type sanctum!",
        "Gym Guide: Every match here fights under the NEW MOON FIELD, and Warden Nyx fights DOUBLE battles! Dark and Ghost moves hit 1.5x harder, Fairy moves are halved, and Moonlight / Night Daze / Dark Pulse shine!",
        "Gym Guide: Hot tip — pack a Magical Seed! Under the New Moon it grants +1 Accuracy and Focus Energy the instant your Pokémon steps onto the velvet!",
        "Gym Guide: And listen to Nyx's rule for these halls: shuttered lanterns turn Shadow Guards to stare at the light — open the right lantern, and slip past behind their back!",
    ]))
    E.append(_make_npc('Umbreon Lantern-Bearer', (13, 14), 'Followers/UMBREON', 'left', [
        "Umbreon: Umbre...! (Its golden rings brighten softly in the gloom, lighting the crimson carpet toward the north archway.)",
    ], step_anime=True))

    # Velvet Shadow Rest Bench at (4..5, 15) — solid bench prop + full party heal!
    rest_ruby = (
        'if pbConfirmMessage(_INTL("A cushioned obsidian-and-velvet shadow bench warmed by twin bronze braziers. Rest your team?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("Your Pokémon rest quietly in the warm lantern glow. Fully restored!"))\n'
        'end'
    )
    for bx in (4, 5):
        E.append({
            'type': 'event',
            'name': f'Shadow Rest Bench {bx}',
            'at': [bx, 15],
            'pages': [{'trigger': 'action', 'commands': [{'script': rest_ruby}]}],
        })

    # Twin Warden Statues (solid 2x3 props at (7,13) & (14,13) -> sign plaques on solid bases (7,15) & (15,15)!)
    statue_txt = (
        "UNDERVEILED HALL OF WHISPERS — GYM 16.\n"
        "WARDEN: NYX CALLOWAY (Shadow Broker · Dark · New Moon Double Battle).\n"
        "REGISTERED CHALLENGERS: Sahar Ostrand · Rook Calder."
    )
    E.append(_sign('Warden Statue West', (7, 15), statue_txt))
    E.append(_sign('Warden Statue East', (15, 15), statue_txt))

    # SAFE TEACH MECHANIC: Shuttered Demo Lantern at (14, 10) + Watching Shadow Guard at (13, 8) + Teach Gate at (11, 7)!
    t_lamp_off = _resolve_tile(T_LAMP_OFF)
    t_lamp_on = _resolve_tile(T_LAMP_ON)
    t_gate_shut = _resolve_tile(T_GATE_SHUT)
    t_gate_open = _resolve_tile(T_GATE_OPEN)

    demo_lantern_ruby = (
        f'cur = $game_switches[{S_G16_430_DEMO}]\n'
        'pbSEPlay("Anim/Switch", 85, 100) rescue nil\n'
        f'$game_switches[{S_G16_430_DEMO}] = !cur\n'
        '$game_map.need_refresh = true\n'
        'if !cur\n'
        '  pbMessage(_INTL("Click! You slide open the brass lantern shutter. Amber light floods the east pillar!"))\n'
        '  pbMessage(_INTL("The Shadow Guard snaps his head toward the open flame — stepping clear of the central archway!"))\n'
        '  pbMessage(_INTL("Nyx (over speaking-tube): \\"Light is a lie you tell guards, darling. Remember that in the Gallery ahead.\\""))\n'
        'else\n'
        '  pbMessage(_INTL("Clack! You shut the lantern hood. Darkness returns, and the Shadow Guard turns back to watch the north arch."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Teach Shuttered Lantern',
        'at': [14, 10],
        'pages': [
            {'graphic': {'tile': t_lamp_off}, 'trigger': 'action', 'commands': [{'script': demo_lantern_ruby}]},
            {'cond': {'switch': S_G16_430_DEMO}, 'graphic': {'tile': t_lamp_on}, 'trigger': 'action', 'commands': [{'script': demo_lantern_ruby}]},
        ],
    })
    E.append({
        'type': 'event',
        'name': 'Vestibule Shadow Guard',
        'at': [13, 8],
        'pages': [
            {
                'graphic': {'sprite': 'trainer_BURGLAR', 'dir': 'left'},
                'trigger': 'action', 'move': 'fixed',
                'commands': [
                    "Shadow Guard: Eyes straight ahead on the central arch! Nobody passes unless something draws my gaze...",
                    "Tip: Slide open the Shuttered Lantern just south-east of here!",
                ],
            },
            {
                'cond': {'switch': S_G16_430_DEMO},
                'graphic': {'sprite': 'trainer_BURGLAR', 'dir': 'down'},
                'trigger': 'action', 'move': 'fixed',
                'commands': [
                    "Shadow Guard: Huh? Who cracked open that shutter?! ...Wait, don't mind me, keep walking—",
                ],
            },
        ],
    })
    # Teach Shadow Veil across central arch (10..12, 7) — clears when Teach Lantern S489 is open OR S301 Puzzle Skip!
    for gx in (10, 11, 12):
        E.append({
            'type': 'event',
            'name': f'TeachGate_{gx}',
            'at': [gx, 7],
            'pages': [
                {
                    'graphic': {'tile': t_gate_shut}, 'trigger': 'action',
                    'commands': [
                        "Shadow Guard's sightline seals the archway! Slide open the Shuttered Lantern at the right pillar to turn his gaze away.",
                    ],
                },
                {'cond': {'switch': S_G16_430_DEMO}, 'graphic': {'tile': t_gate_open}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'graphic': {'tile': t_gate_open}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # Visible MAGICALSEED gift in NW alcove (8, 10)
    E.append(_visible_item((8, 10), 'MAGICALSEED', 'Item 430 MagicalSeed'))

    # Paint Nocturnal Obsidian-and-Velvet Vestibule
    m.paint()
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                if 9 <= x <= 13 and 4 <= y <= 17:
                    m.L[0, y, x] = T_PAVE[(x + y) % 4]
                else:
                    m.L[0, y, x] = T_OBSIDIAN[(x * 3 + y * 5) % 4]

    # Crimson & midnight carpet runner leading from South Exit to North Archway
    for y in range(5, 19):
        for x in (10, 11, 12):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                part = ('n' if y == 5 else 's' if y == 18 else '') + ('w' if x == 10 else 'e' if x == 12 else '')
                m.L[0, y, x] = P1('lm_carpet_' + (part or 'c'))

    # Brass moon-line inlay framing the teach chamber
    for x in range(8, 15):
        m.L[0, 6, x] = P1('lm_inlay_h')
        m.L[0, 12, x] = P1('lm_inlay_h')

    _paint_abyss_chasm(m, chasm, seed=430)

    # Architectural Props: Twin Warden Statues, Velvet Bench, Pillars, Chandeliers, 4 Intact Blazing Braziers!
    _put_over(m, 'lm_statue', 7, 13, solid=True)
    _put_over(m, 'lm_statue', 14, 13, solid=True)
    _put_over(m, 'lm_bench', 4, 15, solid=True)
    _put_over(m, 'lm_pillar', 8, 4, solid=True)
    _put_over(m, 'lm_pillar', 14, 4, solid=True)
    _put_over(m, 'lm_chand', 10, 1, solid=False)
    _put_over(m, 'lm_pdoor_open', 11, 4, solid=False)
    for bx, by in ((8, 12), (14, 12), (9, 4), (13, 4)):
        _place_brazier(m, bx, by, braziers)

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t

    Lr = RC.resolve(m.L, TID).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _verify_gym_map(
        Lr, E, start=(11, 17), label='Map 430 Underveil Gym Entrance',
        braziers=braziers, must_be_clear=[(11, 17), (11, 16), (11, 5), (11, 4)],
        seal_chasm_mask=chasm,
    )

    spec = {
        'id': 430,
        'name': 'Underveil Gym - Entrance',
        'parent': 420,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-22, -20, 14, 10],
        'metadata': {
            'Name': 'Underveil Gym - Entrance',
            'SnapEdges': True,
            'MapPosition': UND_POS,
            'BattleBack': 'indoor3',
        },
        'biome': 'interior',
        'tileset': TID,
        'events': E,
    }
    _write_gym_spec(430, Lr, spec, '430_underveil_gym_430.yaml',
                    '# GENERATED by mapgen/layouts/underveil_gym.py (Batch 4D): Gym 16 Entrance Vestibule (23x19).\n')
    return Lr


# =================================================================================================
# 2. MAP 431 — UNDERVEIL GYM - PUZZLE ROOM 1 ("Gallery of Shadows", 29x25, TS 60 cvZ, :NEW_MOON)
# =================================================================================================
def build_431():
    prove_431_bfs()
    W, H = 29, 25
    m = _new_shadow_hall(W, H, seed=431)

    # Full hall interior floor -> sculpt deep nocturnal chasm around 5 Alcove Platforms + 5 Planar Shadow Bridges!
    m.box(2, 2, 26, 23, FLOOR, '.')
    m.plan_cliffs(rows=3)

    # Define 5 Alcove Platforms + 5 Planar Bridges (ZERO crossings!)
    walk = np.zeros((H, W), dtype=bool)
    # Platforms:
    walk[19:24, 10:19] = True   # S: South Entry Alcove (x=10..18, y=19..23)
    walk[10:18, 2:9] = True     # W: West Cloister Alcove (x=2..8, y=10..17)
    walk[11:17, 11:18] = True   # C: Central Shadow Alcove (x=11..17, y=11..16)
    walk[10:18, 20:27] = True   # E: East Gallery Alcove (x=20..26, y=10..17)
    walk[4:8, 10:19] = True     # N: North Vault Landing (x=10..18, y=4..7)

    # 5 Planar Bridges (each 1-tile-wide gate pinch point -> 0 bypasses!):
    # G1 (S <-> W): south-west catwalk (x=5..10, y=20 & x=5, y=18..20) — gate at (9, 20)
    walk[20, 5:10] = True
    walk[18:20, 5] = True
    # G2 (S <-> C): central south catwalk (x=14, y=17..18) — gate at (14, 18)
    walk[17:19, 14] = True
    # G3 (W <-> E): upper cross-gallery bridge (x=6..22, y=9) — gate at (14, 9)
    walk[9, 6:23] = True
    # G4 (C <-> E): central east catwalk (x=18..19, y=14) — gate at (18, 14)
    walk[14, 18:20] = True
    # G5 (E <-> N): north-east vault approach (x=24, y=5..9 & x=19..24, y=5) — gate at (20, 5)
    walk[5:10, 24] = True
    walk[5, 19:25] = True

    chasm = np.zeros((H, W), dtype=bool)
    for y in range(4, 24):
        for x in range(2, 27):
            if not walk[y, x]:
                chasm[y, x] = True

    # Guard Watch Pillars jutting into the chasm right beside each shadow bridge!
    guard_pillars = [(8, 18), (16, 17), (14, 8), (22, 6)]
    for gx, gy in guard_pillars:
        chasm[gy, gx] = False  # Solid stone perch island in the chasm

    E = []
    braziers = []
    t_lamp_off = _resolve_tile(T_LAMP_OFF)
    t_lamp_on = _resolve_tile(T_LAMP_ON)
    t_gate_shut = _resolve_tile(T_GATE_SHUT)
    t_gate_open = _resolve_tile(T_GATE_OPEN)

    # South Exit (14, 23) -> 430 Entrance; North Exit (14, 4) -> 432 The Vault
    E.append({
        'type': 'warp', 'name': 'Return to Vestibule (430)', 'at': [14, 23],
        'to': {'map': 430, 'x': 11, 'y': 5, 'dir': 'down'}, 'se': 'Door exit',
    })
    E.append({
        'type': 'warp', 'name': 'Portal to The Vault (432)', 'at': [14, 4],
        'to': {'map': 432, 'x': 14, 'y': 22, 'dir': 'up'}, 'se': 'Door enter',
    })

    # Bridge state refresh script (sets self-switch A on Gate_G1..G5 cleanly from S380..S383 + S384 + S301!)
    sync_431_rb = (
        f'l1 = $game_switches[{S_G16_L1}]\n'
        f'l2 = $game_switches[{S_G16_L2}]\n'
        f'l3 = $game_switches[{S_G16_L3}]\n'
        f'l4 = $game_switches[{S_G16_L4}]\n'
        f'skip = $game_switches[{S_G16_GALLERY_DONE}] || $game_switches[{S_PUZZLE_SKIP}]\n'
        'st = {\n'
        '  "Gate_G1" => (skip || l1 || l2 || l4),\n'
        '  "Gate_G2" => (skip || (!l1 && (l2 || l4))),\n'
        '  "Gate_G3" => (skip || (l2 && l3)),\n'
        '  "Gate_G4" => (skip || (l3 && l4)),\n'
        '  "Gate_G5" => (skip || (!l1 && !l2 && l3 && l4)),\n'
        '}\n'
        '$game_map.events.each do |eid, ev|\n'
        '  nm = ev.name.to_s\n'
        '  if st.key?(nm)\n'
        '    $game_self_switches[[431, eid, "A"]] = st[nm]\n'
        '  end\n'
        'end\n'
        '$game_map.need_refresh = true\n'
    )

    # 4 Shuttered Lanterns (L1=S380 on S, L2=S381 on W, L3=S382 on C, L4=S383 on E)
    lantern_defs = [
        (1, S_G16_L1, (16, 20), 'Lantern 1 (South Entry)',
         'Lantern 1 shutter OPENED — Guard 1 looks west (G1 opens), but his glare sweeps the center lane (G2 shuts)!',
         'Lantern 1 shutter CLOSED — Darkness falls on the center lane (G2 opens when L2 or L4 is lit)!'),
        (2, S_G16_L2, (5, 11), 'Lantern 2 (West Cloister)',
         'Lantern 2 shutter OPENED — Guard 1 fixes on the West Cloister (keeps G1 & G2 ready; pairs with L3 for G3)!',
         'Lantern 2 shutter CLOSED — West glare fades, freeing Guard 3 to turn cleanly toward Lantern 4!'),
        (3, S_G16_L3, (14, 12), 'Lantern 3 (Central Alcove)',
         'Lantern 3 shutter OPENED — Central amber light pulls Guard 2 inward (arms upper bridge G3 & east lane G4)!',
         'Lantern 3 shutter CLOSED — Central flame hooded; Guard 2 resumes watching the upper bridges.'),
        (4, S_G16_L4, (23, 11), 'Lantern 4 (East Gallery)',
         'Lantern 4 shutter OPENED — East flame draws Guard 3 away from the Vault Arch (arms G4 & G5 once L1 & L2 are dark)!',
         'Lantern 4 shutter CLOSED — Guard 3 turns back to watch the north Vault Landing.'),
    ]
    for idx, sw, pos, lname, msg_on, msg_off in lantern_defs:
        rb_toggle = (
            'pbSEPlay("Anim/Switch", 85, 100) rescue nil\n'
            f'cur = $game_switches[{sw}]\n'
            f'$game_switches[{sw}] = !cur\n'
            f'{sync_431_rb}'
            f'pbMessage(_INTL(!cur ? {msg_on!r} : {msg_off!r}))'
        )
        E.append({
            'type': 'event',
            'name': lname,
            'at': list(pos),
            'pages': [
                {'graphic': {'tile': t_lamp_off}, 'trigger': 'action', 'commands': [{'script': rb_toggle}]},
                {'cond': {'switch': sw}, 'graphic': {'tile': t_lamp_on}, 'trigger': 'action', 'commands': [{'script': rb_toggle}]},
            ],
        })

    # 5 Shadow-Veil Bridge Gates (G1..G5) — solid cv_gate_shut when Guard watches, walkable cv_gate_open when turned!
    gate_defs = [
        ('Gate_G1', (9, 20), "Shadow Bridge G1 (S <-> W): Watched by Guard 1! Open Lantern 1 (or L2/L4) to turn his gaze."),
        ('Gate_G2', (14, 18), "Shadow Bridge G2 (S <-> C): Guard 1's glare seals this lane! Close Lantern 1 while Lantern 2 (or L4) stays lit."),
        ('Gate_G3', (14, 9), "Upper Bridge G3 (W <-> E): Guard 2 watches the high catwalk! Light BOTH Lantern 2 and Lantern 3."),
        ('Gate_G4', (18, 14), "East Bridge G4 (C <-> E): Guard 2's east sightline blocks you! Light BOTH Lantern 3 and Lantern 4."),
        ('Gate_G5', (20, 5), "Vault Bridge G5 (E <-> N): Guard 3 guards the exit! Keep Lanterns 3 & 4 OPEN, and CLOSE Lanterns 1 & 2 so Guard 3 stares east!"),
    ]
    for gname, gpos, gmsg in gate_defs:
        E.append({
            'type': 'event',
            'name': gname,
            'at': list(gpos),
            'pages': [
                {'graphic': {'tile': t_gate_shut}, 'trigger': 'action', 'commands': [gmsg]},
                {'cond': {'self': 'A'}, 'graphic': {'tile': t_gate_open}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # Informant "Crow" at (11, 20) — live status, 3-tier hints, Reset, & S301 Puzzle Skip!
    crow_431_ruby = (
        f'l1 = $game_switches[{S_G16_L1}] ? "OPEN" : "shut"\n'
        f'l2 = $game_switches[{S_G16_L2}] ? "OPEN" : "shut"\n'
        f'l3 = $game_switches[{S_G16_L3}] ? "OPEN" : "shut"\n'
        f'l4 = $game_switches[{S_G16_L4}] ? "OPEN" : "shut"\n'
        'pbMessage(_INTL("Informant Crow: Gallery of Shadows — Lanterns: L1={1}, L2={2}, L3={3}, L4={4}.", l1, l2, l3, l4))\n'
        'cmd = pbMessage(_INTL("Need a whisper from Nyx\'s informants?"), [\n'
        '  _INTL("Read the shadow rules"),\n'
        '  _INTL("Give me the exact route"),\n'
        '  _INTL("Reset all four lanterns"),\n'
        '  _INTL("Unlock all bridges (Accessibility Skip)"),\n'
        '  _INTL("Nothing, thanks")\n'
        '], 5)\n'
        'case cmd\n'
        'when 0\n'
        '  pbMessage(_INTL("Crow: Opening a lantern turns the nearest guard — but too many lit lanterns stretch their sight! Sometimes you must CLOSE a lantern behind you."))\n'
        '  pbMessage(_INTL("Crow: G5 to the Vault only opens when L1 & L2 are SHUT while L3 & L4 are OPEN!"))\n'
        'when 1\n'
        '  pbMessage(_INTL("Crow: Step by step: 1) Open L1 -> cross G1 to West -> Open L2. 2) Return to South -> CLOSE L1 -> cross G2 to Center -> Open L3."))\n'
        '  pbMessage(_INTL("Crow: 3) Loop via South to West -> cross high bridge G3 to East -> Open L4. 4) Return to West -> CLOSE L2 -> loop South->Center->East (G1, G2, G4) -> cross G5 to the Vault!"))\n'
        'when 2\n'
        f'  $game_switches[{S_G16_L1}] = false; $game_switches[{S_G16_L2}] = false\n'
        f'  $game_switches[{S_G16_L3}] = false; $game_switches[{S_G16_L4}] = false\n'
        f'  {sync_431_rb}'
        '  pbMessage(_INTL("Crow: All four lantern shutters closed cleanly."))\n'
        'when 3\n'
        f'  $game_switches[{S_G16_GALLERY_DONE}] = true\n'
        f'  {sync_431_rb}'
        '  pbMessage(_INTL("Crow: Whistle blown! Every Shadow Guard turned away — all five gallery bridges are wide open."))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Informant Crow (431)',
        'at': [11, 20],
        'pages': [{'graphic': {'sprite': 'NPC 28', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': crow_431_ruby}]}],
    })

    # 3 Ambient Shadow Guards standing on chasm watch pillars (visual storytelling — non-blocking!)
    E.append(_make_npc('Shadow Watch Guard 1', (8, 18), 'trainer_BURGLAR', 'down', [
        "Guard 1: My eyes follow the nearest open lantern along the west and center catwalks.",
    ]))
    E.append(_make_npc('Shadow Watch Guard 2', (14, 8), 'trainer_BURGLAR', 'down', [
        "Guard 2: Keep both the West and Center lanterns burning if you want the high bridge clear.",
    ]))
    E.append(_make_npc('Shadow Watch Guard 3', (22, 6), 'trainer_BURGLAR', 'left', [
        "Guard 3: Only pure eastern lamplight (L3 & L4 lit, L1 & L2 dark) will pull my eyes off the Vault landing!",
    ]))

    # 3 Verified [FREE] PBS Gym 16 Trainers (100% open sightlines!)
    E.append(_trainer(
        (3, 15), 'BURGLAR', 'Tully', 'right',
        "Burglar Tully: Caught slipping through the West Cloister! Let's see how you fight under a New Moon!",
        "Burglar Tully: Slippery as smoke! Don't forget to close Lantern 1 once you light Lantern 2.",
        sight=3,
    ))
    E.append(_trainer(
        (12, 14), 'BURGLAR', 'Latch', 'right',
        "Burglar Latch: Nobody touches the Central Lantern without paying Nyx's toll first!",
        "Burglar Latch: Fair price paid. Light Lantern 3 and check the high north overpass!",
        sight=3,
    ))
    E.append(_trainer(
        (25, 15), 'GAMBLER', 'Jeb', 'left',
        "Gambler Jeb: Five to one you forget to douse Lantern 2 before reaching the Vault! Care to bet?",
        "Gambler Jeb: Lost my shirt AND my lantern oil! Go on — close L2 in the West and loop back through G4!",
        sight=3,
    ))

    # Visible BLACKGLASSES reward on North Vault Landing (11, 5)
    E.append(_visible_item((11, 5), 'BLACKGLASSES', 'Item 431 BlackGlasses'))

    # Paint Obsidian Gallery Platforms, Brass Bridge Trim, Deep Chasm & Braziers!
    m.paint()
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                if 10 <= x <= 18 and 3 <= y <= 7:
                    m.L[0, y, x] = T_PLAZA[(x + y) % 2]        # Pale moonlit Vault Landing N
                elif 11 <= x <= 17 and 11 <= y <= 16:
                    m.L[0, y, x] = T_PAVE[(x + y) % 4]         # Central Alcove C
                elif (y in (5, 9, 14, 20) and not (10 <= x <= 18 and y >= 19)) or (x in (5, 14, 24) and y in (6, 7, 8, 17, 18, 19)):
                    m.L[0, y, x] = T_SLATE[(x + y) % 4]        # Stone catwalk bridges
                else:
                    m.L[0, y, x] = T_OBSIDIAN[(x * 3 + y * 5) % 4]

    # Brass bridge guide inlays on S & N
    for x in range(12, 17):
        m.L[0, 21, x] = P1('lm_inlay_h')
        m.L[0, 6, x] = P1('lm_inlay_h')

    _paint_abyss_chasm(m, chasm, seed=431)
    # Stone floor caps for the 4 chasm watch pillars
    for gx, gy in guard_pillars:
        m.L[0, gy, gx] = T_PAVE[0]

    _put_over(m, 'lm_pdoor_open', 14, 4, solid=False)
    for bx, by in ((10, 21), (18, 21), (12, 4), (16, 4), (2, 10), (26, 10)):
        _place_brazier(m, bx, by, braziers)

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t

    Lr = RC.resolve(m.L, TID).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _verify_gym_map(
        Lr, E, start=(14, 22), label='Map 431 Gallery of Shadows',
        braziers=braziers, must_be_clear=[(14, 22), (14, 23), (14, 5), (14, 4)],
        seal_chasm_mask=chasm,
    )

    spec = {
        'id': 431,
        'name': 'Underveil Gym - Puzzle Room 1',
        'parent': 420,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-24, -22, 16, 10],
        'metadata': {
            'Name': 'Underveil Gym - Puzzle Room 1',
            'SnapEdges': True,
            'MapPosition': UND_POS,
            'BattleBack': 'indoor3',
        },
        'biome': 'interior',
        'tileset': TID,
        'events': E,
    }
    _write_gym_spec(431, Lr, spec, '431_underveil_gym_431.yaml',
                    '# GENERATED by mapgen/layouts/underveil_gym.py (Batch 4D): Gym 16 Gallery of Shadows (29x25, BFS-proven).\n')
    return Lr


# =================================================================================================
# 3. MAP 432 — UNDERVEIL GYM - PUZZLE ROOM 2 ("The Vault — Knowledge Moves the Walls", 29x25, :NEW_MOON)
# =================================================================================================
def build_432():
    prove_432_bfs()
    W, H = 29, 25
    m = _new_shadow_hall(W, H, seed=432)

    # One grand vaulted obsidian hall (wall y=1..3, walkable y=4..23) partitioned by abyssal moats & iron vault bars
    # into 5 crisp chambers (H, R1, R2, R3, X) joined ONLY by the 5 shifting 1-wide vault doors (d1..d5)!
    m.box(2, 2, 26, 23, FLOOR, '.')
    m.plan_cliffs(rows=3)

    walk = np.zeros((H, W), dtype=bool)
    walk[4:7, 8:21] = True      # X: North Pre-Warden Sanctuary (x=8..20, y=4..6)
    walk[10:17, 2:10] = True    # R1: West Dossier Vault — Dossier A (x=2..9, y=10..16)
    walk[10:17, 12:17] = True   # R3: Central Inner Vault — Dossier C (x=12..16, y=10..16)
    walk[10:17, 19:27] = True   # R2: East Dossier Vault — Dossier B (x=19..26, y=10..16)
    walk[20:24, 7:22] = True    # H: South Entry Hall (x=7..21, y=20..23)

    # 5 Planar 1-Wide Vault Door Thresholds (ZERO bypasses!):
    walk[17:20, 8] = True       # d1: H <-> R1 (door at (8, 18))
    walk[17:20, 20] = True      # d2: H <-> R2 (door at (20, 18))
    walk[13, 17:19] = True      # d3: R2 <-> R3 (door at (17, 13))
    walk[13, 10:12] = True      # d5: R1 <-> R3 (door at (11, 13))
    walk[7:10, 14] = True       # d4: R3 <-> X (door at (14, 8))

    chasm = np.zeros((H, W), dtype=bool)
    for y in range(4, 24):
        for x in range(2, 27):
            if not walk[y, x]:
                chasm[y, x] = True

    E = []
    braziers = []
    t_pdoor_shut = _resolve_tile(T_PDOOR_SHUT)
    t_pdoor_open = _resolve_tile(T_PDOOR_OPEN)
    t_lamp_off = _resolve_tile(T_LAMP_OFF)
    t_lamp_on = _resolve_tile(T_LAMP_ON)

    # Canonical Door Sync Formula (updates S480..S484 cleanly from S485..S487 + S301!)
    sync_432_rb = (
        f'a = $game_switches[{S_G16_DOS_A}]\n'
        f'b = $game_switches[{S_G16_DOS_B}]\n'
        f'c = $game_switches[{S_G16_DOS_C}]\n'
        f'skip = $game_switches[{S_PUZZLE_SKIP}]\n'
        f'$game_switches[{S_G16_D1}] = (skip || (a == b))\n'
        f'$game_switches[{S_G16_D2}] = (skip || b)\n'
        f'$game_switches[{S_G16_D3}] = true\n'
        f'$game_switches[{S_G16_D5}] = (skip || (a == c))\n'
        f'$game_switches[{S_G16_D4}] = (skip || (a && b && c))\n'
        '$game_map.need_refresh = true\n'
    )

    # 1-Shot Vault Initializer Autorun (sets d1, d3, d5 OPEN on first entry with zero delay/message!)
    E.append({
        'type': 'event',
        'name': 'VaultDoorInit',
        'at': [2, 2],
        'pages': [
            {
                'trigger': 'autorun',
                'through': True,
                'commands': [{'script': f'{sync_432_rb}$game_switches[{S_G16_VAULT_INIT}] = true\n$game_map.need_refresh = true'}],
            },
            {
                'cond': {'switch': S_G16_VAULT_INIT},
                'trigger': 'action',
                'through': True,
                'commands': [],
            },
        ],
    })

    # South Exit (14, 23) -> 431; North Portal (14, 4) -> 433 Warden Nyx Arena!
    E.append({
        'type': 'warp', 'name': 'Return to Gallery (431)', 'at': [14, 23],
        'to': {'map': 431, 'x': 14, 'y': 5, 'dir': 'down'}, 'se': 'Door exit',
    })
    E.append({
        'type': 'warp', 'name': 'Portal to Warden Nyx Arena (433)', 'at': [14, 4],
        'to': {'map': 433, 'x': 11, 'y': 18, 'dir': 'up'}, 'se': 'Door enter',
    })

    # 5 Shifting Vault Doors (d1..d5 = S480..S484)
    door_defs = [
        ('Door_d1', (8, 18), S_G16_D1, "Vault Door d1 (H <-> R1): Sealed! Taking or returning Dossier A (West) or Dossier B (East) shifts this wall."),
        ('Door_d2', (20, 18), S_G16_D2, "Vault Door d2 (H <-> R2): Sealed! Take Dossier B (East Vault) to open this passage."),
        ('Door_d3', (17, 13), S_G16_D3, "Vault Door d3 (R2 <-> R3): Always unlocked."),
        ('Door_d5', (11, 13), S_G16_D5, "Vault Door d5 (R1 <-> R3): Sealed! Dossier A (West) and Dossier C (Center) toggle this wall."),
        ('Door_d4', (14, 8), S_G16_D4, "Vault Exit Seal d4 (R3 <-> X): Locked! Nyx's lock demands ALL THREE secret dossiers (A, B, and C) carried together!"),
    ]
    for dname, dpos, dsw, dmsg in door_defs:
        E.append({
            'type': 'event',
            'name': dname,
            'at': list(dpos),
            'pages': [
                {'graphic': {'tile': t_pdoor_shut}, 'trigger': 'action', 'commands': [dmsg]},
                {'cond': {'switch': dsw}, 'graphic': {'tile': t_pdoor_open}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # 3 Reversible Secret Dossier Lecterns (A in R1, B in R2, C in R3) — each with real canonical secrets & Trap-That-Teaches!
    dossier_a_ruby = (
        'pbSEPlay("Anim/Switch", 85, 100) rescue nil\n'
        f'held = $game_switches[{S_G16_DOS_A}]\n'
        f'$game_switches[{S_G16_DOS_A}] = !held\n'
        f'{sync_432_rb}'
        'if !held\n'
        '  pbMessage(_INTL("You take DOSSIER A — \\"Underveil Guard Rotas & Lift Codes\\". Heavy stone bolts slide across doors d1 and d5!"))\n'
        f'  if !$game_switches[{S_G16_D1}] && !$game_switches[{S_G16_D5}]\n'
        '    pbMessage(_INTL("Nyx (over speaking-tube): \\"Caught with your hand in the drawer, darling. Put it back, or stay.\\""))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("You return DOSSIER A to the West Vault drawer. Doors d1 and d5 shift back open!"))\n'
        'end'
    )
    dossier_b_ruby = (
        'pbSEPlay("Anim/Switch", 85, 100) rescue nil\n'
        f'held = $game_switches[{S_G16_DOS_B}]\n'
        f'$game_switches[{S_G16_DOS_B}] = !held\n'
        f'{sync_432_rb}'
        'if !held\n'
        '  pbMessage(_INTL("You take DOSSIER B — \\"The Sump Barons\' Tithe Ledger\\". Doors d1 and d2 shift across the stone vault!"))\n'
        'else\n'
        '  pbMessage(_INTL("You return DOSSIER B to the East Vault drawer. Doors d1 and d2 shift back!"))\n'
        'end'
    )
    dossier_c_ruby = (
        'pbSEPlay("Anim/Switch", 85, 100) rescue nil\n'
        f'held = $game_switches[{S_G16_DOS_C}]\n'
        f'$game_switches[{S_G16_DOS_C}] = !held\n'
        f'{sync_432_rb}'
        'if !held\n'
        '  if $game_switches && $game_switches[195]\n'
        '    pbMessage(_INTL("You take DOSSIER C — \\"FILE: CRUCIBLE-01 (Margin note in Nyx\'s hand: What Director Orin is actually wiring beneath Crownhaven\'s Altar Stage.)\\""))\n'
        '  else\n'
        '    pbMessage(_INTL("You take DOSSIER C — \\"FILE: UNIMPRINTED-01 (Margin note in Nyx\'s hand: Something in your chest is older than Zenith.)\\""))\n'
        '  end\n'
        f'  if $game_switches[{S_G16_D4}]\n'
        '    pbSEPlay("Door exit", 85, 100) rescue nil\n'
        '    pbMessage(_INTL("ALL THREE DOSSIERS HELD! Every bolt in the Vault retracts — North Sanctuary Door d4 swings wide open!"))\n'
        '  else\n'
        '    pbMessage(_INTL("Door d5 shifted! (Vault Exit d4 still demands ALL THREE dossiers — A, B, and C — held together!)"))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("You return DOSSIER C to the Central Vault plinth. Door d5 shifts back."))\n'
        'end'
    )

    for dname, dpos, dsw, druby in (
        ('Dossier A (West Vault)', (4, 11), S_G16_DOS_A, dossier_a_ruby),
        ('Dossier B (East Vault)', (24, 11), S_G16_DOS_B, dossier_b_ruby),
        ('Dossier C (Central Vault)', (14, 11), S_G16_DOS_C, dossier_c_ruby),
    ):
        E.append({
            'type': 'event',
            'name': dname,
            'at': list(dpos),
            'pages': [
                {'graphic': {'tile': t_lamp_on}, 'trigger': 'action', 'commands': [{'script': druby}]},
                {'cond': {'switch': dsw}, 'graphic': {'tile': t_lamp_off}, 'trigger': 'action', 'commands': [{'script': druby}]},
            ],
        })

    # Informant "Crow" in South Entry Hall H at (11, 21) — live status, 3-tier hints, Reset, & S301 Skip!
    crow_432_ruby = (
        f'a = $game_switches[{S_G16_DOS_A}] ? "HELD" : "drawer"\n'
        f'b = $game_switches[{S_G16_DOS_B}] ? "HELD" : "drawer"\n'
        f'c = $game_switches[{S_G16_DOS_C}] ? "HELD" : "drawer"\n'
        'pbMessage(_INTL("Informant Crow: The Vault — Dossiers: A(West)={1}, B(East)={2}, C(Center)={3}.", a, b, c))\n'
        'cmd = pbMessage(_INTL("Every secret moves the walls. Want a hint?"), [\n'
        '  _INTL("Hint 1: How do the dossiers move doors?"),\n'
        '  _INTL("Hint 2: What order should I take them?"),\n'
        '  _INTL("Hint 3: Give me the exact 12-step solution"),\n'
        '  _INTL("Reset Vault dossiers & doors"),\n'
        '  _INTL("Open all Vault doors (Accessibility Skip)"),\n'
        '  _INTL("No thanks")\n'
        '], 6)\n'
        'case cmd\n'
        'when 0\n'
        '  pbMessage(_INTL("Crow: Every secret changes who can walk where. Read before you take — and if a door seals you in, just put the dossier back!"))\n'
        '  pbMessage(_INTL("Crow: A toggles d1 & d5. B toggles d1 & d2. C toggles d5 and unlocks exit d4 when you hold all three!"))\n'
        'when 1\n'
        '  pbMessage(_INTL("Crow: Take the one that opens the way you came in — loop through R1 -> R3 -> R2 and grab Dossier B FIRST!"))\n'
        'when 2\n'
        '  pbMessage(_INTL("Crow: Exact path: 1) H->R1(d1)->R3(d5)->R2(d3) and TAKE B. 2) R2->R3(d3)->R1(d5) and TAKE A."))\n'
        '  pbMessage(_INTL("Crow: 3) R1->H(d1)->R2(d2)->R3(d3) and TAKE C! All doors unlock — walk straight north through d4 to Warden Nyx!"))\n'
        'when 3\n'
        f'  $game_switches[{S_G16_DOS_A}] = false; $game_switches[{S_G16_DOS_B}] = false; $game_switches[{S_G16_DOS_C}] = false\n'
        f'  {sync_432_rb}'
        '  pbMessage(_INTL("Crow: All three dossiers returned to their vaults; doors d1, d3, d5 reopened."))\n'
        'when 4\n'
        f'  $game_switches[{S_G16_DOS_A}] = true; $game_switches[{S_G16_DOS_B}] = true; $game_switches[{S_G16_DOS_C}] = true\n'
        f'  {sync_432_rb}'
        '  pbMessage(_INTL("Crow: Vault master-key turned — all five doors are wide open!"))\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Informant Crow (432)',
        'at': [11, 21],
        'pages': [{'graphic': {'sprite': 'NPC 28', 'dir': 'right'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': crow_432_ruby}]}],
    })

    # 3 Verified [FREE] PBS Gym 16 Trainers (completing ALL 6 canonical Gym 16 trainers with 100% open sightlines!)
    E.append(_trainer(
        (5, 14), 'ROCKER', 'Bragi', 'right',
        "Rocker Bragi: Reaching for Dossier A already? Better check the walls — and better beat my team first!",
        "Rocker Bragi: Killer tempo! Careful though: snatch Dossier A first and those steel doors slam right shut!",
        sight=3,
    ))
    E.append(_trainer(
        (23, 14), 'LADY', 'Rosamund', 'left',
        "Informant Rosamund: Everything in the East Vault has a price, darling. Let's appraise your party!",
        "Informant Rosamund: Worth every coin. Take Dossier B — you'll like which doors it opens.",
        sight=3,
    ))
    E.append(_trainer(
        (13, 15), 'COOLTRAINER_F', 'Lucasta', 'right',
        "Defector Lucasta: Left the Hollow for Nyx's New Moon court — and my Dark partners thrive in this vault!",
        "Defector Lucasta: You cut straight through the illusion! Take Dossier C once you hold A and B.",
        sight=2,
    ))

    # PRE-WARDEN HEAL BENCH on North Sanctuary X (10..11, 5) right before Warden Nyx's Arena (433)!
    heal_x_ruby = (
        'if pbConfirmMessage(_INTL("Pre-Warden Shadow Sanctuary Bench: Rest and heal your entire team before facing Warden Nyx in a New Moon Double Battle?"))\n'
        '  pbFadeOutIn { $player.heal_party if $player }\n'
        '  pbMessage(_INTL("A quiet lantern burns beside the bench. Your Pokémon are completely restored and ready for Warden Nyx!"))\n'
        'end'
    )
    for hx in (10, 11):
        E.append({
            'type': 'event',
            'name': f'Pre-Warden Rest Bench {hx}',
            'at': [hx, 5],
            'pages': [{'trigger': 'action', 'commands': [{'script': heal_x_ruby}]}],
        })
    E.append(_visible_item((18, 5), 'FULLRESTORE', 'Item 432 FullRestore'))

    # Paint Vault Chamber Floors, Abyssal Vault Dividers, Iron Vault Bars, Benches & Braziers!
    m.paint()
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                if 4 <= y <= 6:
                    m.L[0, y, x] = T_PLAZA[(x + y) % 2]        # Pale moonlit Sanctuary X
                elif 12 <= x <= 16 and 10 <= y <= 16:
                    m.L[0, y, x] = T_PAVE[(x + y) % 4]         # Central Vault R3
                elif 20 <= y <= 23:
                    m.L[0, y, x] = T_SLATE[(x + y) % 4]        # Entry Hall H
                else:
                    m.L[0, y, x] = T_OBSIDIAN[(x * 3 + y * 5) % 4]

    # Carpet strips leading to north portal & entry
    for y in range(4, 7):
        m.L[0, y, 14] = P1('lm_carpet_c')
    for y in range(20, 24):
        m.L[0, y, 14] = P1('lm_carpet_c')

    # Brass dossier floor cues in H, R1, R2, R3
    for x in (8, 20):
        m.L[0, 20, x] = P1('lm_inlay_v')
    m.L[0, 12, 4] = P1('lm_inlay_h')
    m.L[0, 12, 24] = P1('lm_inlay_h')
    m.L[0, 12, 14] = P1('lm_inlay_h')

    _paint_abyss_chasm(m, chasm, seed=432)
    # Wrought-iron vault bars along the horizontal chasm dividers (y=8 and y=18, skipping the 3 vertical doorways!)
    for x in range(2, 27):
        if chasm[8, x]:
            m.over.append((1, x, 8, P1('lm_bars_m')))
        if chasm[18, x]:
            m.over.append((1, x, 18, P1('lm_bars_m')))

    _put_over(m, 'lm_bench', 10, 5, solid=True)
    _put_over(m, 'lm_pdoor_open', 14, 4, solid=False)
    for bx, by in ((9, 21), (19, 21), (8, 4), (20, 4), (3, 10), (25, 10)):
        _place_brazier(m, bx, by, braziers)

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t

    Lr = RC.resolve(m.L, TID).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _verify_gym_map(
        Lr, E, start=(14, 22), label='Map 432 The Vault',
        braziers=braziers, must_be_clear=[(14, 22), (14, 23), (14, 5), (14, 4), (14, 12)],
        seal_chasm_mask=chasm,
    )

    spec = {
        'id': 432,
        'name': 'Underveil Gym - Puzzle Room 2',
        'parent': 420,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-24, -22, 16, 10],
        'metadata': {
            'Name': 'Underveil Gym - Puzzle Room 2',
            'SnapEdges': True,
            'MapPosition': UND_POS,
            'BattleBack': 'indoor3',
        },
        'biome': 'interior',
        'tileset': TID,
        'events': E,
    }
    _write_gym_spec(432, Lr, spec, '432_underveil_gym_432.yaml',
                    '# GENERATED by mapgen/layouts/underveil_gym.py (Batch 4D): Gym 16 The Vault (29x25, BFS-proven 12-action).\n')
    return Lr


# =================================================================================================
# 4. MAP 433 — UNDERVEIL GYM - WARDEN ARENA ("New Moon Stage", 23x21, TS 60 cvZ, :NEW_MOON Double!)
# =================================================================================================
def build_433():
    W, H = 23, 21
    m = _new_shadow_hall(W, H, seed=433)

    # Grand nocturnal theater-court + Elevated 3-Row North Dais for Warden Nyx!
    # TER y=2..8 -> north wall y=1..3, walkable dais y=4..7, 3-row dais drop & 5-wide stairs y=8..10, court y=11..19!
    m.box(3, 9, 19, 19, FLOOR, '.')     # Main lunar battle court
    m.box(5, 2, 17, 8, TER, '.')        # Elevated 3-row Warden Dais
    m.stairs(9, 8, w=5, n=3, c='.')     # 5-wide ceremonial marble stairs spanning y=8..10!
    m.plan_cliffs(rows=3)

    # Twin deep abyssal shadow wells flanking the battle court
    chasm = np.zeros((H, W), dtype=bool)
    chasm[12:17, 3:5] = True
    chasm[12:17, 18:20] = True

    E = []
    braziers = []

    # South Return Portal (11, 19) -> 432 North Sanctuary X
    E.append({
        'type': 'warp', 'name': 'Return to Vault Sanctuary (432)', 'at': [11, 19],
        'to': {'map': 432, 'x': 14, 'y': 5, 'dir': 'down'}, 'se': 'Door exit',
    })

    # East Fast-Return Shadow Lift Pad (17, 17) -> direct shortcut back to 430 Entrance!
    E.append({
        'type': 'warp', 'name': 'Fast-Return Shadow Lift (430)', 'at': [17, 17],
        'to': {'map': 430, 'x': 11, 'y': 16, 'dir': 'down'}, 'se': 'Door exit',
    })

    # East Dais Vault Archway (17, 4) <-> 434 The Ledger (Optional Gym 16 Mastery Room!)
    E.append({
        'type': 'warp', 'name': 'Door to The Ledger (434)', 'at': [17, 4],
        'to': {'map': 434, 'x': 8, 'y': 11, 'dir': 'up'}, 'se': 'Door enter',
    })

    # WARDEN NYX CALLOWAY — Canonical Ch17 New Moon DOUBLE Battle (`Prismfall.gym_battle(16, double: true)`)!
    nyx_ruby = (
        'won = (defined?(Prismfall) && Prismfall.respond_to?(:has_badge?) && Prismfall.has_badge?(16)) || '
        '($player && $player.badges.is_a?(Array) && $player.badges[15])\n'
        'if won\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Paid in full, sweetheart. Meet me back at my Moon Market stall — we have business to trade."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,smug]Nyx: And if you kept those three dossiers from the Vault, my Ledger sits behind the east arch on this dais. One dossier buys one strongbox."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,smug]Nyx: Otherwise feel free to take the fast-return shadow lift pad by the east steps."))\n'
        'else\n'
        '  if (pfm_get(:sakuga_ch17_nyx) rescue false)\n'
        '    pbMessage(_INTL("\\\\pf[NYX,smug]Nyx: Forgive the scorch-mark on the carpet, sweetheart. The Directorate\'s house-call left soot on my hem."))\n'
        '  end\n'
        '  pbMessage(_INTL("\\\\pf[NYX,smug]Nyx: Everything has a price, sweetheart. Yours just went up."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Nothing on my field is what it looks like."))\n'
        '  pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Neither am I. Neither are you, I suspect. Let\'s find out which of us is better at it."))\n'
        '  win = if defined?(Prismfall) && Prismfall.respond_to?(:gym_battle)\n'
        '          Prismfall.gym_battle(16, double: true)\n'
        '        else\n'
        '          setBattleRule("field", :NEW_MOON)\n'
        '          setBattleRule("double")\n'
        '          TrainerBattle.start(:LEADER_NYX, "Nyx")\n'
        '        end\n'
        '  if win\n'
        '    pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Paid in full."))\n'
        '    if defined?(Prismfall) && Prismfall.respond_to?(:award_badge)\n'
        '      Prismfall.award_badge(16)\n'
        '    elsif $player && $player.badges.is_a?(Array)\n'
        '      $player.badges[15] = true\n'
        '    end\n'
        '    pbMessage(_INTL("You received the VEIL BADGE from Warden Nyx!"))\n'
        '    pbReceiveItem(:TM79) if !$bag.has?(:TM79)\n'
        f'    $game_variables[{V_CH17_STEP}] = 4 if $game_variables[{V_CH17_STEP}].to_i < 4\n'
        '    pbMessage(_INTL("\\\\pf[NYX,neutral]Nyx: Take TM79 Dark Pulse too. And come find me at my empty stall in the Moon Market — I have Meridian\'s plans for the Festival arena, if you\'re willing to pay my price."))\n'
        '    pbMessage(_INTL("\\\\pf[NYX,smug]Nyx: Oh — and the east arch on this dais opens onto my Ledger room. One Vault dossier buys one strongbox, if you can slip past the two guards."))\n'
        '  end\n'
        'end'
    )
    E.append({
        'type': 'event',
        'name': 'Warden Nyx',
        'at': [11, 5],
        'pages': [{'graphic': {'sprite': 'NYX', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
                   'commands': [{'script': nyx_ruby}]}],
    })
    E.append(_make_npc('Nyx Zoroark', (9, 5), 'Followers/ZOROARK', 'down', [
        "Zoroark: Grrr-haah... (Its crimson mane flickers as shadows ripple across the New Moon floor.)",
    ], step_anime=True))
    E.append(_make_npc('Nyx Grimmsnarl', (13, 5), 'Followers/GRIMMSNARL', 'down', [
        "Grimmsnarl: Grraoom! (Coiled hair-tendrils flex beneath the lantern-light.)",
    ], step_anime=True))

    # Paint Nocturnal New Moon Battle Stage: Pale Moonlit Center Court + Brass Crescent Inlays + Obsidian Dais!
    m.paint()
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                if 7 <= x <= 15 and 12 <= y <= 17:
                    m.L[0, y, x] = T_PLAZA[(x + y) % 2]        # Clean moonlit double-battle court
                elif 4 <= y <= 7:
                    m.L[0, y, x] = T_PAVE[(x + y) % 4]         # Elevated Warden Dais
                else:
                    m.L[0, y, x] = T_OBSIDIAN[(x * 3 + y * 5) % 4]

    # Brass battle-court border inlay (7..15, 12..17)
    for x in range(7, 16):
        m.L[0, 12, x] = P1('lm_inlay_h')
        m.L[0, 17, x] = P1('lm_inlay_h')
    for y in range(12, 18):
        m.L[0, y, 7] = P1('lm_inlay_v')
        m.L[0, y, 15] = P1('lm_inlay_v')
    m.L[0, 12, 7] = P1('lm_inlay_se')
    m.L[0, 12, 15] = P1('lm_inlay_sw')
    m.L[0, 17, 7] = P1('lm_inlay_ne')
    m.L[0, 17, 15] = P1('lm_inlay_nw')

    # Crimson runner down dais center & fast-return lift marker tile
    for y in (5, 6, 7):
        m.L[0, y, 11] = P1('lm_carpet_c')
    m.L[0, 17, 17] = P1('lm_grate')

    _paint_abyss_chasm(m, chasm, seed=433)

    # Architectural Props: Twin Warden Statues, Symmetric Stone Pillars, Chandeliers, Ledger Arch & 4 Intact Braziers!
    _put_over(m, 'lm_statue', 6, 4, solid=True)
    _put_over(m, 'lm_statue', 15, 4, solid=True)
    _put_over(m, 'lm_pillar', 5, 12, solid=True)
    _put_over(m, 'lm_pillar', 17, 12, solid=True)
    _put_over(m, 'lm_chand', 10, 1, solid=False)
    _put_over(m, 'lm_pdoor_open', 17, 4, solid=False)
    for bx, by in ((8, 4), (14, 4), (6, 12), (16, 12)):
        _place_brazier(m, bx, by, braziers)

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t

    m.paint_stairs()
    Lr = RC.resolve(m.L, TID).astype(np.int32)
    _fix_autotiles_single_layer(Lr)
    _verify_gym_map(
        Lr, E, start=(11, 18), label='Map 433 Underveil Warden Arena',
        braziers=braziers, must_be_clear=[(11, 18), (11, 19), (11, 6), (11, 7), (17, 17), (17, 4), (17, 5)],
        seal_chasm_mask=chasm,
    )

    spec = {
        'id': 433,
        'name': 'Underveil Gym - Warden Arena',
        'parent': 420,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-24, -22, 18, 10],
        'metadata': {
            'Name': 'Underveil Gym - Warden Arena',
            'SnapEdges': True,
            'MapPosition': UND_POS,
            'BattleBack': 'indoor3',
        },
        'biome': 'interior',
        'tileset': TID,
        'events': E,
    }
    _write_gym_spec(433, Lr, spec, '433_underveil_gym_433.yaml',
                    '# GENERATED by mapgen/layouts/underveil_gym.py (Batch 4D): Gym 16 Warden Nyx Arena (23x21, :NEW_MOON Double, <-> 434 The Ledger).\n')
    return Lr


# =================================================================================================
# 5. MAP 434 — UNDERVEIL GYM - THE LEDGER (Optional Mastery Room, 17x13, parent: 433, TS 60, :NEW_MOON)
# =================================================================================================
def prove_434_bfs():
    """Pure-model BFS over all 2*4 = 8 states of Map 434 (The Ledger):
    Zones: 0=South Stealth Foyer (L1 West Lantern & L2 East Lantern), 1=North Ledger Vault (Desk & 3 Strongboxes).
    Proves:
      1) Central crossfire velvet arch opens ONLY when BOTH L1=1 and L2=1 (0 single-lantern bypasses!).
      2) 0 soft-locks: every reachable state can reach Zone 1 and return to Zone 0.
    """
    def neighbors(st):
        z, l1, l2 = st
        out = []
        if z == 0:
            out.append(('toggle_L1', (0, 1 - l1, l2)))
            out.append(('toggle_L2', (0, l1, 1 - l2)))
            if l1 and l2:
                out.append(('cross_arch(0->1)', (1, l1, l2)))
        else:
            if l1 and l2:
                out.append(('cross_arch(1->0)', (0, l1, l2)))
        return out

    start = (0, 0, 0)
    q = deque([start])
    parent = {start: (None, None)}
    first_goal = None
    while q:
        st = q.popleft()
        if st[0] == 1 and first_goal is None:
            first_goal = st
        for act, nxt in neighbors(st):
            if nxt not in parent:
                parent[nxt] = (st, act)
                q.append(nxt)

    assert first_goal == (1, 1, 1), f'434 BFS FAIL: unexpected goal state {first_goal}'
    for st in parent:
        if st[0] == 1:
            assert st[1] == 1 and st[2] == 1, f'434 BFS FAIL: bypass at {st}'

    # Reverse-BFS for 0 soft-locks
    all_r = set(parent.keys())
    rev = {st: [] for st in all_r}
    for st in all_r:
        for _, nxt in neighbors(st):
            if nxt in rev:
                rev[nxt].append(st)
    can_win = {st for st in all_r if st[0] == 1}
    rq = deque(can_win)
    while rq:
        st = rq.popleft()
        for prev in rev[st]:
            if prev not in can_win:
                can_win.add(prev)
                rq.append(prev)
    assert all_r == can_win, f'434 BFS FAIL: soft-locks {all_r - can_win}'
    print(f'  [BFS PROOF] Map 434 The Ledger: {len(all_r)}/8 reachable states, 0 bypasses, 0 soft-locks (requires both L1 & L2)!')


def build_434():
    """Map 434: Underveil Gym - The Ledger (17x13, parent: 433, TS 60 cvZ, :NEW_MOON).
    Optional Gym 16 Mastery Room (`design/GYM_PUZZLES.md` L1802-1808):
      - Sculpted dark obsidian vault interior framed in dark void with depthkit wall-base AO, brass wall sconces,
        crimson velvet runner, and twin blazing braziers.
      - Two-guard lantern-only stealth foyer (Guard West + Guard East crossfire over velvet arch; open BOTH West
        and East shuttered brass lanterns to draw both gazes away and slip past to Nyx's Ledger!).
      - Nyx's Ledger desk (`lm_desk` at (7..8, 5)): choose which of the 3 Vault dossiers to sell back to Nyx
        (`:rotas` -> Strongbox I TM-rich, `:tithe` -> Strongbox II Seed-rich, `:file` -> Strongbox III Gilded Chain
        Bill of Sale lore revealing her sale to Voss). Recorded as Core choice key `:g16_ledger` + `V966`.
      - All 3 strongboxes award base `MAGICALSEED` x2 + `BLACKGLASSES` x1 + box-specific extra!
    """
    prove_434_bfs()
    W, H = 17, 13
    m = _new_shadow_hall(W, H, seed=434)

    # Sculpted dark vault interior framed in clean dark void:
    # m.box(2, 1, 14, 10) -> 3-row north wall occupies y=0..2, walkable vault chamber x=2..14, y=3..10!
    m.box(2, 1, 14, 10, FLOOR, '.')
    m.box(7, 10, 9, 11, FLOOR, '.')
    m.box(8, 11, 8, 12, FLOOR, '.')
    m.plan_cliffs(rows=3)

    E = []
    braziers = []

    # South Return Warp (8, 12) <-> 433 Warden Arena East Dais (17, 5, down)
    E.append({
        'type': 'warp',
        'name': 'Return to Warden Arena (433)',
        'at': [8, 12],
        'to': {'map': 433, 'x': 17, 'y': 5, 'dir': 'down'},
        'se': 'Door exit',
    })

    t_lamp_off = _resolve_tile(T_LAMP_OFF)
    t_lamp_on = _resolve_tile(T_LAMP_ON)
    t_gate_shut = _resolve_tile(T_GATE_SHUT)
    t_gate_open = _resolve_tile(T_GATE_OPEN)

    def _lantern_434_ruby(sw_id, side_label, guard_label):
        return (
            f'cur = $game_switches[{sw_id}]\n'
            'pbSEPlay("Anim/Switch", 85, 100) rescue nil\n'
            f'$game_switches[{sw_id}] = !cur\n'
            f'both = $game_switches[{S_G16_434_L1}] && $game_switches[{S_G16_434_L2}]\n'
            f'$game_switches[{S_G16_434_OPEN}] = both\n'
            '$game_map.need_refresh = true\n'
            'if !cur\n'
            f'  pbMessage(_INTL("Click! You slide open the {side_label} brass lantern shutter. Warm amber light spills across the floor — {guard_label} snaps his gaze down toward the flame!"))\n'
            '  if both\n'
            '    pbSEPlay("Door open", 80, 105) rescue nil\n'
            '    pbMessage(_INTL("Both Vault Guards have turned their eyes away from the central velvet arch. The path to Nyx\'s Ledger is clear!"))\n'
            '  end\n'
            'else\n'
            f'  pbMessage(_INTL("Clack! You close the {side_label} lantern hood. {guard_label} turns back to watch the central vault arch."))\n'
            'end'
        )

    # Vault Shuttered Lantern West (3, 9) & East (13, 9)
    for lx, side, g_lbl, sw_id in (
        (3, 'west', 'the West Shadow Guard', S_G16_434_L1),
        (13, 'east', 'the East Shadow Guard', S_G16_434_L2),
    ):
        rb = _lantern_434_ruby(sw_id, side, g_lbl)
        E.append({
            'type': 'event',
            'name': f'Ledger Lantern {side.title()}',
            'at': [lx, 9],
            'pages': [
                {'graphic': {'tile': t_lamp_off}, 'trigger': 'action', 'commands': [{'script': rb}]},
                {'cond': {'switch': sw_id}, 'graphic': {'tile': t_lamp_on}, 'trigger': 'action', 'commands': [{'script': rb}]},
            ],
        })

    # Two Patrolling/Watching Shadow Guards covering the central velvet arch (lanterns-only stealth!)
    E.append({
        'type': 'event',
        'name': 'Ledger Guard West',
        'at': [5, 8],
        'pages': [
            {
                'graphic': {'sprite': 'trainer_BURGLAR', 'dir': 'right'},
                'trigger': 'action', 'move': 'fixed',
                'commands': [
                    "Vault Guard: Nyx's Ledger isn't for sightseers. My eyes stay glued on that velvet arch unless something moves in the west corner...",
                ],
            },
            {
                'cond': {'switch': S_G16_434_L1},
                'graphic': {'sprite': 'trainer_BURGLAR', 'dir': 'down'},
                'trigger': 'action', 'move': 'fixed',
                'commands': [
                    "Vault Guard: Who cracked that brass shutter open? ...Could've sworn the draft did it.",
                ],
            },
        ],
    })
    E.append({
        'type': 'event',
        'name': 'Ledger Guard East',
        'at': [11, 8],
        'pages': [
            {
                'graphic': {'sprite': 'trainer_BURGLAR', 'dir': 'left'},
                'trigger': 'action', 'move': 'fixed',
                'commands': [
                    "Vault Guard: Crossfire watch, rookie — even if my partner blinks, I've still got the arch covered!",
                ],
            },
            {
                'cond': {'switch': S_G16_434_L2},
                'graphic': {'sprite': 'trainer_BURGLAR', 'dir': 'down'},
                'trigger': 'action', 'move': 'fixed',
                'commands': [
                    "Vault Guard: Huh — east lantern's wide open again. Hold on, I'm checking the wick...",
                ],
            },
        ],
    })

    # Crossfire Shadow Sightline Veil across central velvet archway (7..9, 7) — clears when BOTH lanterns open OR S301!
    for gx in (7, 8, 9):
        E.append({
            'type': 'event',
            'name': f'Gate_434_{gx}',
            'at': [gx, 7],
            'pages': [
                {
                    'graphic': {'tile': t_gate_shut}, 'trigger': 'action',
                    'commands': [
                        "Both Shadow Guards have crossfire sightlines on the velvet archway! Open BOTH shuttered brass lanterns on the left and right walls to draw their gazes away.",
                    ],
                },
                {'cond': {'switch': S_G16_434_OPEN}, 'graphic': {'tile': t_gate_open}, 'trigger': 'action', 'through': True, 'commands': []},
                {'cond': {'switch': S_PUZZLE_SKIP}, 'graphic': {'tile': t_gate_open}, 'trigger': 'action', 'through': True, 'commands': []},
            ],
        })

    # NYX'S LEDGER DESK (`lm_desk` 2x1 solid at (7..8, 5)) — Sell back ONE of the 3 dossiers to unlock ONE strongbox!
    ledger_ruby = (
        f'pick = $game_variables[{V_G16_LEDGER}].to_i\n'
        'if pick == 1\n'
        '  pbMessage(_INTL("Nyx\'s Ledger lies open to a crossed-out entry: \\"Guard Rotas — Returned.\\" The WEST strongbox (TMs) is unlocked."))\n'
        'elsif pick == 2\n'
        '  pbMessage(_INTL("Nyx\'s Ledger lies open to a crossed-out entry: \\"Sump Barons\' Tithe — Returned.\\" The CENTER strongbox (Field Seeds) is unlocked."))\n'
        'elsif pick == 3\n'
        '  if $game_switches && $game_switches[195]\n'
        '    pbMessage(_INTL("Nyx\'s Ledger lies open to a crossed-out entry: \\"CRUCIBLE-01 — Returned.\\" The EAST strongbox (Directorate Lore) is unlocked."))\n'
        '  else\n'
        '    pbMessage(_INTL("Nyx\'s Ledger lies open to a crossed-out entry: \\"UNIMPRINTED-01 — Returned.\\" The EAST strongbox (Gilded Chain Lore) is unlocked."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Nyx\'s velvet-bound Ledger rests under a brass lamp. A neat brass note sits atop the pages:"))\n'
        '  pbMessage(_INTL("\\"Everything has a price, sweetheart. Return ONE of the three dossiers you lifted from my Vault, and its matching strongbox clicks open.\\""))\n'
        '  cmd = pbMessage(_INTL("Which dossier will you sell back to Nyx? (You may only choose ONE!)"), [\n'
        '    _INTL("Guard Rotas (unlocks West TM Strongbox)"),\n'
        '    _INTL("Sump Barons\' Tithe (unlocks Center Seed Strongbox)"),\n'
        '    _INTL("Your Own File (unlocks East Lore Strongbox)"),\n'
        '    _INTL("Step away for now")\n'
        '  ], 4)\n'
        '  if cmd == 0\n'
        '    pbSEPlay("Mining found all", 85, 100) rescue nil\n'
        f'    $game_variables[{V_G16_LEDGER}] = 1\n'
        '    pfm_set(:g16_ledger, :rotas) if defined?(pfm_set)\n'
        '    $game_map.need_refresh = true\n'
        '    pbMessage(_INTL("You slide the Guard Rotas dossier into the Ledger\'s brass clasp. A sharp click echoes from the WEST strongbox!"))\n'
        '  elsif cmd == 1\n'
        '    pbSEPlay("Mining found all", 85, 100) rescue nil\n'
        f'    $game_variables[{V_G16_LEDGER}] = 2\n'
        '    pfm_set(:g16_ledger, :tithe) if defined?(pfm_set)\n'
        '    $game_map.need_refresh = true\n'
        '    pbMessage(_INTL("You slide the Sump Barons\' Tithe dossier into the Ledger\'s brass clasp. A sharp click echoes from the CENTER strongbox!"))\n'
        '  elsif cmd == 2\n'
        '    pbSEPlay("Mining found all", 85, 100) rescue nil\n'
        f'    $game_variables[{V_G16_LEDGER}] = 3\n'
        '    pfm_set(:g16_ledger, :file) if defined?(pfm_set)\n'
        '    $game_map.need_refresh = true\n'
        '    if $game_switches && $game_switches[195]\n'
        '      pbMessage(_INTL("You slide the Crucible file — CRUCIBLE-01 — into the Ledger\'s brass clasp. A heavy iron latch unlocks in the EAST strongbox!"))\n'
        '    else\n'
        '      pbMessage(_INTL("You slide your own file — UNIMPRINTED-01 — into the Ledger\'s brass clasp. A heavy iron latch unlocks in the EAST strongbox!"))\n'
        '    end\n'
        '  end\n'
        'end'
    )
    for dx in (7, 8):
        E.append({
            'type': 'event',
            'name': "Nyx's Ledger" if dx == 8 else "Nyx's Ledger Desk",
            'at': [dx, 5],
            'pages': [{'trigger': 'action', 'commands': [{'script': ledger_ruby}]}],
        })

    # THREE LOCKED STRONGBOXES along North Vault Wall (`lm_gearbox` solid at (4, 3), (8, 3), (12, 3))!
    # Base reward on ANY box: Magical Seed x2 + Black Glasses x1 + box-specific extra!
    box1_ruby = (
        'if $game_self_switches[[434, @event_id, "A"]]\n'
        '  pbMessage(_INTL("Strongbox I (TMs) stands empty, its velvet lining smelling faintly of ozone and ink."))\n'
        f'elsif $game_variables[{V_G16_LEDGER}].to_i == 1\n'
        '  pbSEPlay("Mining found all", 90, 105) rescue nil\n'
        '  pbMessage(_INTL("Strongbox I pops open! Inside rest Nyx\'s nocturnal combat reserves:"))\n'
        '  pbReceiveItem(:MAGICALSEED, 2)\n'
        '  pbReceiveItem(:BLACKGLASSES, 1)\n'
        '  pbReceiveItem(:TM12) if !$bag.has?(:TM12)\n'
        '  pbReceiveItem(:TM30) if !$bag.has?(:TM30)\n'
        '  pbReceiveItem(:TM63) if !$bag.has?(:TM63)\n'
        '  pbMessage(_INTL("Claimed Magical Seed x2, Black Glasses, TM12 Taunt, TM30 Shadow Ball, and TM63 Nasty Plot!"))\n'
        '  $game_self_switches[[434, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        f'elsif $game_variables[{V_G16_LEDGER}].to_i > 0\n'
        '  pbMessage(_INTL("Strongbox I (TM Reserve) is deadbolted shut. Only the Guard Rotas dossier would have opened it."))\n'
        'else\n'
        '  pbMessage(_INTL("Strongbox I — engraved \\"TACTICS & TMs.\\" Locked tight. Check Nyx\'s Ledger desk to strike a bargain."))\n'
        'end'
    )
    box2_ruby = (
        'if $game_self_switches[[434, @event_id, "A"]]\n'
        '  pbMessage(_INTL("Strongbox II (Field Seeds) stands empty, dusted with silver pollen."))\n'
        f'elsif $game_variables[{V_G16_LEDGER}].to_i == 2\n'
        '  pbSEPlay("Mining found all", 90, 105) rescue nil\n'
        '  pbMessage(_INTL("Strongbox II pops open! Velvet trays brim with smuggled Field Seeds:"))\n'
        '  pbReceiveItem(:MAGICALSEED, 2)\n'
        '  pbReceiveItem(:BLACKGLASSES, 1)\n'
        '  pbReceiveItem(:ELECTRICSEED, 2)\n'
        '  pbReceiveItem(:GRASSYSEED, 2)\n'
        '  pbReceiveItem(:MISTYSEED, 2)\n'
        '  pbReceiveItem(:PSYCHICSEED, 2)\n'
        '  pbReceiveItem(:ELEMENTALSEED, 1)\n'
        '  pbMessage(_INTL("Claimed Magical Seed x2, Black Glasses, Electric/Grassy/Misty/Psychic Seed x2 each, and Elemental Seed!"))\n'
        '  $game_self_switches[[434, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        f'elsif $game_variables[{V_G16_LEDGER}].to_i > 0\n'
        '  pbMessage(_INTL("Strongbox II (Field Seed Vault) is deadbolted shut. Only the Sump Barons\' Tithe dossier would have opened it."))\n'
        'else\n'
        '  pbMessage(_INTL("Strongbox II — engraved \\"FIELD SEEDS.\\" Locked tight. Check Nyx\'s Ledger desk to strike a bargain."))\n'
        'end'
    )
    box3_ruby = (
        'if $game_self_switches[[434, @event_id, "A"]]\n'
        '  if $game_switches && $game_switches[195]\n'
        '    pbMessage(_INTL("Strongbox III (The Silent Conduit) lies open — a single wax seal marked \\"ORIN\\" remains in the corner."))\n'
        '  else\n'
        '    pbMessage(_INTL("Strongbox III (Gilded Chain Bill of Sale) lies open — a single wax seal marked \\"VOSS\\" remains in the corner."))\n'
        '  end\n'
        f'elsif $game_variables[{V_G16_LEDGER}].to_i == 3\n'
        '  pbSEPlay("Mining found all", 90, 105) rescue nil\n'
        '  if $game_switches && $game_switches[195]\n'
        '    pbMessage(_INTL("Strongbox III clicks open. Beneath a pouch of New Moon keepsakes lies a folded parchment stamped with the Directorate\'s wax seal:"))\n'
        '    pbMessage(_INTL("\\"CONTRACT — THE SILENT CONDUIT. Transfer of thirty-nine undercity courier routes beneath Zenith Plate and Crownhaven\'s Altar Stage. Counter-signed: NYX CALLOWAY — Buyer: DIRECTORATE FIXER ILANA.\\""))\n'
        '    pbMessage(_INTL("Margin note in Nyx\'s crisp ink: \\"Orin bought Nadir\'s silence with my routes. When the Festival comes due, remember who held the lantern — and who cut the wick.\\""))\n'
        '  else\n'
        '    pbMessage(_INTL("Strongbox III clicks open. Beneath a pouch of New Moon keepsakes lies a folded parchment stamped with Meridian\'s wax seal:"))\n'
        '    pbMessage(_INTL("\\"BILL OF SALE — THE GILDED CHAIN. Transfer of one Undercity broker\'s ledger, thirty-nine informant routes, and silent passage beneath Zenith Plate. Counter-signed: NYX CALLOWAY — Buyer: DIRECTOR VOSS.\\""))\n'
        '    pbMessage(_INTL("Margin note in Nyx\'s crisp ink: \\"He paid for Nadir\'s breathing room with my name. When the Festival comes due, remember who held the chain — and who broke it.\\""))\n'
        '  end\n'
        '  pbReceiveItem(:MAGICALSEED, 2)\n'
        '  pbReceiveItem(:BLACKGLASSES, 1)\n'
        '  pbReceiveItem(:DARKGEM, 2)\n'
        '  pbReceiveItem(:DUSKSTONE, 1)\n'
        '  pfm_set(:g16_ledger_bill, true) if defined?(pfm_set)\n'
        '  $game_self_switches[[434, @event_id, "A"]] = true\n'
        '  $game_map.need_refresh = true\n'
        f'elsif $game_variables[{V_G16_LEDGER}].to_i > 0\n'
        '  if $game_switches && $game_switches[195]\n'
        '    pbMessage(_INTL("Strongbox III (The Silent Conduit) is deadbolted shut. Only the Crucible file (CRUCIBLE-01) would have opened it."))\n'
        '  else\n'
        '    pbMessage(_INTL("Strongbox III (The Gilded Chain) is deadbolted shut. Only your own file (UNIMPRINTED-01) would have opened it."))\n'
        '  end\n'
        'else\n'
        '  pbMessage(_INTL("Strongbox III — engraved with a broken link. Locked tight. Check Nyx\'s Ledger desk to strike a bargain."))\n'
        'end'
    )
    for bx, bname, bruby in (
        (4, 'Strongbox I (TMs)', box1_ruby),
        (8, 'Strongbox II (Seeds)', box2_ruby),
        (12, 'Strongbox III (Gilded Chain Lore)', box3_ruby),
    ):
        E.append({
            'type': 'event',
            'name': bname,
            'at': [bx, 3],
            'pages': [{'trigger': 'action', 'commands': [{'script': bruby}]}],
        })

    # Paint Sculpted Dark Obsidian Vault Floor, Moonlit Sanctum Pad, Crimson Velvet Runner & Brass Inlays!
    m.paint()
    for y in range(H):
        for x in range(W):
            if m.cls[y, x] == '.' and not m.cliff[y, x]:
                if 6 <= x <= 10 and 4 <= y <= 6:
                    m.L[0, y, x] = T_PLAZA[(x + y) % 2]
                elif 3 <= y <= 6:
                    m.L[0, y, x] = T_PAVE[(x + y) % 4]
                else:
                    m.L[0, y, x] = T_OBSIDIAN[(x * 3 + y * 5) % 4]
            elif m.cls[y, x] != '.' and not m.cliff[y, x]:
                # Clean dark void framing outside the sculpted obsidian vault walls
                m.L[0, y, x] = T_NADIR[(x * 5 + y * 3) % 3]
                m.L[1, y, x] = 0
                m.L[2, y, x] = 0

    # Deep crimson velvet runner along central axis (x=8, y=6..12)
    for y in range(6, 13):
        if m.cls[y, 8] == '.' and not m.cliff[y, 8]:
            m.L[0, y, 8] = P1('lm_carpet_c')

    # Brass moon-line inlay framing the strongbox gallery (x=3..13, y=4) and lower foyer (x=4..12, y=10)
    for x in range(3, 14):
        if x not in (7, 8, 9):
            m.L[0, 4, x] = P1('lm_inlay_h')
    for x in range(4, 13):
        if x != 8:
            m.L[0, 10, x] = P1('lm_inlay_h')

    # Wrought-iron vault bars across y=7 separating foyer & ledger sanctum (leaving ONLY central velvet arch x=7..9!)
    for x in range(2, 15):
        if x not in (7, 8, 9):
            m.over.append((1, x, 7, P1('lm_bars_m')))
            m.taken[7, x] = True

    # Nyx's Ledger Desk (`lm_desk` 2x1 solid at (7..8, 5)) + Three Strongboxes (`lm_gearbox` solid at (4,3), (8,3), (12,3))
    _put_over(m, 'lm_desk', 7, 5, solid=True)
    for bx in (4, 8, 12):
        _put_over(m, 'lm_gearbox', bx, 3, solid=True)

    # Vault Bookshelves (`mn_books` 1x2 at (2,2) & (14,2) -> solid base at (2,3) & (14,3)), Brass Wall Lanterns & Braziers!
    _put_over(m, 'mn_books', 2, 2, solid=True)
    _put_over(m, 'mn_books', 14, 2, solid=True)
    for sx in (4, 6, 10, 12):
        _put_over(m, 'mn_sconce', sx, 2, solid=False)
    for bx, by in ((2, 9), (14, 9)):
        _place_brazier(m, bx, by, braziers)

    for z, x, y, t in m.over:
        if m.inb(x, y):
            m.L[z, y, x] = t

    # Clear Cave.paint()'s L2 wall-base AO (25851) strictly under solid props along y=3 so solid strongboxes & bookshelves
    # stay pas=0x0f (zero passguard hits, zero over_trigger!), while keeping 25851 AO across every walkable wall-base tile!
    for sx in (2, 4, 8, 12, 14):
        m.L[2, 3, sx] = 0

    Lr = RC.resolve(m.L, TID).astype(np.int32)
    _fix_autotiles_single_layer(Lr)

    # Seal outer dark void rim with PG.blocker so 0% stray passable void tiles exist
    void_mask = (m.cls != '.') & (~m.cliff)
    ts60 = R.tilesets()[TID]
    blk = PG.blocker(ts60)
    import build as B_mod
    for y in range(H):
        for x in range(W):
            if void_mask[y, x] and B_mod.cell_passable(Lr, ts60, x, y):
                Lr[2, y, x] = blk

    # Mandatory Prismfall Grand Map v2 interior depthkit wall-base AO & directional cast shadows (passability_diffs == 0!)
    # Nyx's Ledger Desk (7..8, 5) casts NW->SE east drop shadow on (9, 5) and south AO on (7..8, 6)!
    cliff_bases = DK.extract_cliff_base_cells(m)
    avoid_shad = {tuple(e['at']) for e in E} | {(bx, by) for bx, by in braziers} | {(bx, by + 1) for bx, by in braziers}
    Lr, shad_stats = DK.apply_cast_shadows(
        Lr, TID,
        building_rects=[(7, 5, 2, 1)],
        cliff_base_rows=cliff_bases,
        avoid_pts=avoid_shad,
        auto_detect=False,
        in_place=True,
    )
    assert shad_stats['passability_diffs'] == 0, f'Map 434 depthkit passability regression: {shad_stats}'
    print(f'  [DEPTHKIT OK] Map 434 The Ledger wall-base AO & desk shadows: {shad_stats}')

    _verify_gym_map(
        Lr, E, start=(8, 11), label='Map 434 Underveil Gym - The Ledger',
        braziers=braziers, must_be_clear=[(8, 11), (8, 12), (8, 6), (8, 4), (4, 4), (12, 4)],
        seal_chasm_mask=void_mask,
    )

    spec = {
        'id': 434,
        'name': 'Underveil Gym - The Ledger',
        'parent': 433,
        'bgm': 'Gym',
        'field': FIELD,
        'map_audio': {'bgm': 'Gym - Warden Hall', 'bgs': ''},
        'tone': [-24, -22, 18, 10],
        'metadata': {
            'Name': 'Underveil Gym - The Ledger',
            'SnapEdges': True,
            'MapPosition': UND_POS,
            'BattleBack': 'indoor3',
        },
        'biome': 'interior',
        'tileset': TID,
        'events': E,
    }
    _write_gym_spec(434, Lr, spec, '434_underveil_gym_434.yaml',
                    '# GENERATED by mapgen/layouts/underveil_gym.py (Hand-Off A1): Gym 16 Optional Mastery Room — The Ledger (17x13, parent: 433, :NEW_MOON).\n')
    return Lr


def main():
    print('=== Act IV Batch 4D + Hand-Off A1: Building Underveil Gym 16 (430..434, Warden Nyx & The Ledger) ===')
    build_430()
    build_431()
    build_432()
    build_433()
    build_434()
    print('=== Underveil Gym 16 (430..434) build & BFS proofs COMPLETE! ===')


if __name__ == '__main__':
    main()
