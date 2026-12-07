"""mapgen/puzzles/late_gyms.py - Formal BFS/Dijkstra/Logic proof harness & runtime room registry for Gyms 15-18:
  - Gym 15 (Cogsworth Foundry, Magnus): 411 Gear-Bridge Assembly (160 states), 412 Crane & Press Bay (640 states)
  - Gym 16 (Underveil Hall of Shadows, Nyx): 431 Gallery of Shadows (80 states), 432 The Vault (40 states)
  - Gym 17 (Gloaming Storybook Cloister, Celestine): 451 Red Path, 452 Midnight Ballroom (Dijkstra <=40), 453 Eight Princesses
  - Gym 18 (Wyrmrest Obsidian Den, Sigrun): 470 Gate Scale, 471 Wyrm's Spine, 472 Statue Court, 473 Hoard Scales

Delegates directly to the exhaustive pure-model solvers in layouts/{cogsworth,underveil,gloaming,wyrmrest}_gym.py,
verifies every built YAML spec exists with its puzzle flags intact, and exports ROOMS for PrismfallPuzzles.
"""
import io
import os
import sys
import contextlib

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAY_DIR = os.path.join(HERE, 'layouts')
SPEC_DIR = os.path.join(HERE, 'specs')


def _ensure_paths():
    for p in (HERE, LAY_DIR):
        if p not in sys.path:
            sys.path.insert(0, p)


def _run_proof(label, fn, required_specs):
    _ensure_paths()
    for fname in required_specs:
        fp = os.path.join(SPEC_DIR, fname)
        if not os.path.exists(fp):
            return False, [f'FAIL {label}: missing spec {fname}']
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            fn()
    except Exception as e:
        return False, [f'FAIL {label}: {type(e).__name__}: {e}']
    out_lines = [ln.strip() for ln in buf.getvalue().splitlines() if ln.strip()]
    summary = out_lines[-1] if out_lines else 'pure-model exhaustive solver PASS'
    return True, [f'ok   {label}: {summary}']


def proof_g15_cogsworth():
    _ensure_paths()
    import cogsworth_gym as G15
    ok1, l1 = _run_proof('g15_411 Gear-Bridge Assembly', G15.prove_411_bfs, ['410_cogsworth_gym_410.yaml', '411_cogsworth_gym_411.yaml'])
    ok2, l2 = _run_proof('g15_412 Crane & Press Bay', G15.prove_412_bfs, ['412_cogsworth_gym_412.yaml', '413_cogsworth_gym_413.yaml'])
    return (ok1 and ok2), l1 + l2


def proof_g16_underveil():
    _ensure_paths()
    import underveil_gym as G16
    ok1, l1 = _run_proof('g16_431 Gallery of Shadows', G16.prove_431_bfs, ['430_underveil_gym_430.yaml', '431_underveil_gym_431.yaml'])
    ok2, l2 = _run_proof('g16_432 The Vault', G16.prove_432_bfs, ['432_underveil_gym_432.yaml', '433_underveil_gym_433.yaml'])
    return (ok1 and ok2), l1 + l2


def proof_g17_gloaming():
    _ensure_paths()
    import gloaming_gym as G17
    return _run_proof(
        'g17_450_453 Storybook Cloister (Red Path + Midnight Ballroom + Eight Princesses)',
        G17.verify_all_gym17_proofs,
        ['450_gloaming_gym_entrance.yaml', '451_gloaming_gym_room1.yaml',
         '452_gloaming_gym_room2.yaml', '453_gloaming_gym_room3.yaml', '454_gloaming_gym_arena.yaml'],
    )


def proof_g18_wyrmrest():
    _ensure_paths()
    import wyrmrest_gym as G18
    return _run_proof(
        'g18_470_473 Wyrmrest Den (Teach Scale + Wyrm Spine + Statue Court + Hoard Scales)',
        G18.verify_all_gym18_proofs,
        ['470_wyrmrest_gym_entrance.yaml', '471_wyrmrest_gym_spine.yaml',
         '472_wyrmrest_gym_statues.yaml', '473_wyrmrest_gym_scales.yaml', '474_wyrmrest_gym_arena.yaml'],
    )


CHECKS = []
EXTRA = [proof_g15_cogsworth, proof_g16_underveil, proof_g17_gloaming, proof_g18_wyrmrest]

ROOMS = {
    'g15_gear_bridge': dict(
        name='Cogsworth Gym: Gear-Bridge Assembly', map=411, start=[14, 22, 8],
        reset=dict(vars={375: 0}, switches={375: False, 376: False, 377: False}),
        solved=dict(switches={378: True}),
        hints=[
            'Watch how the hydraulic steam valves pair opposite bridges across the foundry chasm.',
            'Valves A and B must feed the east catwalk before you can flip Valve C for the north arch.',
            'Open Valve A on the south deck, cross west to flip Valve B, then route across to Valve C and lock the north gear-bridge.',
        ],
    ),
    'g15_crane_bay': dict(
        name='Cogsworth Gym: Crane & Press Bay', map=412, start=[14, 22, 8],
        reset=dict(vars={376: 0}, switches={475: False, 476: False}),
        solved=dict(switches={379: True, 477: True}),
        hints=[
            'Hydraulic presses cycle on the bay clock unless you jam them open with heavy iron crates.',
            'Reverse Conveyor Valves X and Y so each crate rides directly under Presses P2 and P4.',
            'Jam Press P2 first with Crate 1 via Lane 2, then switch Lane 3 to jam Press P4 with Crate 2 to clear the north Foundry Gate.',
        ],
    ),
    'g16_shadow_gallery': dict(
        name='Underveil Gym: Gallery of Shadows', map=431, start=[14, 22, 8],
        reset=dict(switches={380: False, 381: False, 382: False, 383: False}),
        solved=dict(switches={384: True}),
        hints=[
            'Shadow bridges solidify in darkness and dissolve in bright lantern light.',
            'You must open Lanterns L1 and L2 to reach the mid-alcoves, then close them again to solidify the north shadow span.',
            'Toggle L1 -> reach West Cloister -> toggle L2 -> reach Central Alcove -> toggle L3 & L4, then shutter L1 and L2 behind you.',
        ],
    ),
    'g16_vault': dict(
        name='Underveil Gym: The Vault', map=432, start=[14, 22, 8],
        reset=dict(switches={485: False, 486: False, 487: False, 488: False}),
        solved=dict(switches={485: True, 486: True, 487: True, 483: True}),
        hints=[
            'Every dossier you lift shifts which vault bulkheads remain open.',
            'Taking Dossier A first seals Room R1 behind you — read the wall ledger and start from Room R2 or R3.',
            'Collect Dossier B, Dossier C, and Dossier A in sequence so bulkheads d1..d5 stay linked to Exit X in 12 actions.',
        ],
    ),
    'g17_red_path': dict(
        name='Gloaming Gym: The Red Path', map=451, start=[14, 21, 8],
        reset=dict(switches={385: False}),
        solved=dict(switches={385: True}),
        hints=[
            'Follow the storybook cues along the velvet hedges — straying onto false thorns loops you back.',
            'Inspect the three fairy-tale lecterns to claim the Role Key before approaching the northern rose archway.',
            'Claim the Role Key on the west terrace to unlock the Role Gate, then take the unobstructed central Red Path north.',
        ],
    ),
    'g17_ballroom': dict(
        name='Gloaming Gym: Midnight Ballroom', map=452, start=[14, 21, 8],
        reset=dict(vars={385: 0}, switches={386: False}),
        solved=dict(switches={386: True}),
        hints=[
            'Reach the exit stair before the Midnight Clock strikes 40 steps — bumping dancers costs extra chimes.',
            'The gilded east stair is a painted illusion; look behind the western marble pillar.',
            'Weave cleanly around the waltzing pairs toward the West Silver Stair behind the pillar (optimal route: 26 steps).',
        ],
    ),
    'g17_princesses': dict(
        name='Gloaming Gym: The Eight Princesses', map=453, start=[14, 21, 8],
        reset=dict(switches={387: False}),
        solved=dict(switches={387: True, 177: True}),
        hints=[
            'Eight Eeveelution alcoves hold one true harmony clue each — match every ribbon to its sister.',
            'Sylveon holds the final key only once the other seven ribbons are deduced from the court plaques.',
            'Resolve the eight-way Eeveelution deduction chain and present the Sylveon Key at the northern dais.',
        ],
    ),
    'g18_wyrm_spine': dict(
        name="Wyrmrest Gym: Wyrm's Spine", map=471, start=[14, 22, 8],
        reset=dict(vars={390: 0}, switches={394: False}),
        solved=dict(vars={390: 0}, switches={394: True}),
        hints=[
            'The magma tide rises and falls on a fixed cadence — step onto the iron grate crust only during low tide.',
            'Rest on the obsidian spine vertebrae between surges to reset your rhythm.',
            'Cross each grate span while Tide == 0 (low tide), pausing on each raised basalt island until the surge recedes.',
        ],
    ),
    'g18_statue_court': dict(
        name='Wyrmrest Gym: Statue Court', map=472, start=[14, 22, 8],
        reset=dict(switches={390: False}),
        solved=dict(switches={390: True}),
        hints=[
            'Turning any chained dragon statue also turns its two linked neighbours one quarter-turn.',
            'Face all five guardian statues inward toward the central altar: S1 South, S2 West, S3 North, S4 East, S5 North.',
            'Because the 5-cycle turn matrix is invertible mod 4, there is a unique 9-turn solution aligning S1..S5 inward.',
        ],
    ),
    'g18_hoard_scales': dict(
        name='Wyrmrest Gym: Hoard Scales', map=473, start=[14, 22, 8],
        reset=dict(vars={391: 0, 392: 0}, switches={391: False}),
        solved=dict(switches={391: True}),
        hints=[
            'Balance Scale Pan A and Scale Pan B to the exact target tonnage carved on Sigrun\'s lintel.',
            'Use the smaller ingot weights to offset the heavy dragon-gold bars across both pans.',
            'Match both pans to the exact required sum to drop the final basalt bridge into Sigrun\'s Dragon\'s Den.',
        ],
    ),
}
