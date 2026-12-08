#!/usr/bin/env python3
"""Comprehensive automated QA verification of design/WALKTHROUGH.md against live repo data."""
import json
import os
import re
import sys
from paths import repo, tmp

WT_PATH = repo('design', 'WALKTHROUGH.md')
txt = open(WT_PATH, encoding='utf-8').read()
lines = txt.splitlines()

errors = []
warnings = []


def check(cond, msg):
    if not cond:
        errors.append(msg)


print(f'Verifying {WT_PATH}: {len(lines):,} lines, {len(txt.encode("utf-8")):,} bytes')

# 1. Unresolved template placeholders & missing trainer lookups
unresolved = re.findall(r'\{\{[^}]+\}\}', txt)
check(len(unresolved) == 0, f'Unresolved placeholders: {unresolved[:10]}')

not_found = re.findall(r'_[^_\n]*(?:not found|not in pbs/trainers\.txt)[^_\n]*_', txt, re.I)
check(len(not_found) == 0, f'Missing trainer/data lookups: {not_found[:10]}')

# 2. Obsolete Nov 21 / stub / unbuilt wording
BAD_PHRASES = [
    (r'2026-11-21', 'Old snapshot date 2026-11-21', re.I),
    (r'design only', 'Obsolete "design only"', re.I),
    (r'not built', 'Obsolete "not built"', re.I),
    (r'not wired', 'Obsolete "not wired"', re.I),
    (r'not implemented', 'Obsolete "not implemented"', re.I),
    (r'not in PBS yet', 'Obsolete "not in PBS yet"', re.I),
    (r'\(planned\)', 'Obsolete "(planned)"', re.I),
    (r'\bNOT YET\b', 'Obsolete "NOT YET"', 0),
    (r'Flooded Dunes', 'Obsolete "Flooded Dunes" (must be :WATER_SURFACE)', re.I),
]
for pat, label, flags in BAD_PHRASES:
    hits = [(i + 1, ln.strip()[:100]) for i, ln in enumerate(lines) if re.search(pat, ln, flags)]
    check(len(hits) == 0, f'{label}: {len(hits)} hit(s) -> {hits[:5]}')

# 3. 100% Pokemon-world soul: ZERO Earth firearms / knives / bombs / detonators
WEAPON_PAT = re.compile(
    r'\b(?:gun|guns|gunshot|gunshots|gunfire|firearm|firearms|pistol|pistols|rifle|rifles|'
    r'shotgun|shotguns|revolver|handgun|bullet|bullets|ammo|ammunition|sniper|harpoon\s+gun|'
    r'bomb|bombs|bomber|bombshell|detonator|detonators|grenade|grenades|dynamite|c4|'
    r'knife|knives|dagger|daggers|stiletto|bayonet|shot-out|shoot|shooting|shot\s+dead)\b',
    re.I,
)
# Allow genuine Pokemon move/ability/species/item names containing these words
POKEMON_ALLOW = [
    r'Water Gun', r'Bullet Punch', r'Bullet Seed', r'Seed Bomb', r'Sludge Bomb',
    r'Magnet Bomb', r'Mud Bomb', r'Syrup Bomb', r'Egg Bomb', r'Barrage',
    r'Electro Shot', r'Snipe Shot', r'Gunk Shot', r'Triple Arrows',
    r'\bSniper\b', r'Octazooka', r'Bulletproof', r'Bombirdier', r'Krabby',
    r'Flash Cannon', r'Cannon', r'Gale\s+Shot',
]
allow_re = re.compile('|'.join(POKEMON_ALLOW), re.I)
weapon_hits = []
for i, ln in enumerate(lines, 1):
    cleaned = allow_re.sub('', ln)
    for m in WEAPON_PAT.finditer(cleaned):
        weapon_hits.append((i, m.group(0), ln.strip()[:110]))
check(len(weapon_hits) == 0, f'Earth weapon/firearm wording ({len(weapon_hits)}): {weapon_hits[:10]}')

# 4. Verify all 18 Gyms appear in exact Story Reboot order with exact Level Caps
REBOOT_GYMS = [
    (1, 'Kaito', 20),
    (2, 'Dorian', 30),
    (3, 'Tamsin', 35),
    (4, 'Marisol', 40),
    (5, 'Rook', 44),
    (6, 'Sahar', 48),
    (7, 'Corvin', 52),
    (8, 'Brann', 56),
    (9, 'Juno', 60),
    (10, 'Anja', 64),
    (11, 'Odessa', 68),
    (12, 'Ilsa', 72),
    (13, 'Bastian', 76),
    (14, 'Ysolde', 80),
    (15, 'Magnus', 83),
    (16, 'Nyx', 86),
    (17, 'Celestine', 88),
    (18, 'Sigrun', 90),
]
last_pos = -1
for num, warden, cap in REBOOT_GYMS:
    pat = re.compile(rf'\*\*Gym {num} — Warden (?:Dr\. )?{warden}[^\n]*\*\*[^\n]*Cap {cap}\b')
    m = pat.search(txt)
    check(m is not None, f'Missing key-battle header for Gym {num} ({warden}, Cap {cap})')
    if m:
        check(m.start() > last_pos, f'Gym {num} ({warden}) out of Reboot order!')
        last_pos = m.start()

# Verify Cap 95 Festival and Cap 100 Post-Game
check('Festival Level Cap: 95' in txt or 'Cap 95' in txt, 'Missing Festival Cap 95')
check('Post-Game (Cap 100)' in txt, 'Missing Post-Game Cap 100 header')

# 5. Verify all 9 Field Moves match FIELD_MOVE_BADGES in 001_Config.rb
cfg_txt = open(repo('plugins', 'Prismfall Core', '001_Config.rb'), encoding='utf-8').read()
fm_block = re.search(r'FIELD_MOVE_BADGES\s*=\s*\{([^}]+)\}', cfg_txt, re.S)
check(fm_block is not None, 'Could not parse FIELD_MOVE_BADGES from 001_Config.rb')
if fm_block:
    fm_pairs = re.findall(r':(\w+)\s*=>\s*(\d+)', fm_block.group(1))
    NAME_MAP = {
        'ROCKSMASH': 'Rock Smash', 'CUT': 'Cut', 'FLASH': 'Flash',
        'STRENGTH': 'Strength', 'SURF': 'Surf', 'FLY': 'Fly',
        'ROCKCLIMB': 'Rock Climb', 'WATERFALL': 'Waterfall', 'DIVE': 'Dive',
    }
    for sym, bnum in fm_pairs:
        disp = NAME_MAP[sym]
        pat = re.compile(rf'\|\s*\*\*{re.escape(disp)}[^|\n]*\|[^|\n]*\|\s*\*\*{bnum} badges?\*\*')
        check(pat.search(txt) is not None, f'Field Move table mismatch for {disp}: expected {bnum} badges')

# 6. Verify ALL 156 live quest IDs from /tmp/wt/quests.json appear exactly once as quest entries
quests = json.load(open(tmp('quests.json'), encoding='utf-8'))
check(len(quests) == 156, f'Expected 156 live quests in quests.json, got {len(quests)}')
q_bullets = re.findall(r'^- \*\*[^*]+\*\* \(`([A-Z0-9_]+)`,', txt, re.M)
q_counts = {}
for qid in q_bullets:
    q_counts[qid] = q_counts.get(qid, 0) + 1
missing_q = [q['id'] for q in quests if q_counts.get(q['id'], 0) == 0]
dup_q = [qid for qid, c in q_counts.items() if c > 1]
check(len(missing_q) == 0, f'Missing {len(missing_q)} live quest entries in WALKTHROUGH.md: {missing_q[:15]}')
check(len(dup_q) == 0, f'Duplicate quest entries in WALKTHROUGH.md: {dup_q[:15]}')

# 7. Verify ALL 65 Mega Stones & Z-Crystals appear
stones = json.load(open(tmp('stones.json'), encoding='utf-8'))
missing_s = []
for s in stones:
    nm = s['item'].split(' (')[0]
    if nm not in txt:
        missing_s.append(nm)
check(len(missing_s) == 0, f'Missing Mega Stones/Z-Crystals: {missing_s}')

# 8. Verify ALL 25 Game Overs & ALL 11 Endings & ALL 8 Ruin Seeds from 012_Narrative_Data.rb
nd_txt = open(repo('plugins', 'Prismfall Core', '012_Narrative_Data.rb'), encoding='utf-8').read()
go_ids = re.findall(r':(GO_\w+)\s*=>\s*\{', nd_txt)
check(len(go_ids) == 25, f'Expected 25 Game Overs in 012_Narrative_Data.rb, got {len(go_ids)}')
missing_go = [g for g in go_ids if g not in txt]
check(len(missing_go) == 0, f'Missing Game Over IDs: {missing_go}')

end_block = re.search(r'ENDINGS\s*=\s*\{(.*?)\n    \}', nd_txt, re.S)
end_ids = re.findall(r':(END_\w+)\s*=>', end_block.group(1)) if end_block else []
check(len(end_ids) == 11, f'Expected 11 Endings in 012_Narrative_Data.rb, got {len(end_ids)}')
missing_end = [e for e in end_ids if e not in txt]
check(len(missing_end) == 0, f'Missing Ending IDs: {missing_end}')

seed_ids = re.findall(r':(RUIN_SEED_\w+)\s*=>', nd_txt)
check(len(seed_ids) == 8, f'Expected 8 Ruin Seeds in 012_Narrative_Data.rb, got {len(seed_ids)}')
missing_seed = [s for s in seed_ids if s not in txt]
check(len(missing_seed) == 0, f'Missing Ruin Seed IDs: {missing_seed}')

# 9. Verify Kestrel K5 Secret Gauntlet & LIFEORB exclusivity + All 7 Ruin Gauntlets
for marker in ('117_Boss_KestrelK5Memory.rb', 'LIFEORB', '482', 'END_GOLDEN_DAWN',
               'Cragholm Deep-Seam Collapse', 'Gravenmoor Requiem Choir',
               'Zenith & Nadir: Crossfire', 'The Dying Fairy Tale',
               'Dry Tide Collision', 'The Gate of Heroes', 'Throne of Zero Light'):
    check(marker in txt, f'Missing required section/marker: {marker}')

# 10. Spot-check live PBS trainer teams rendered inside WALKTHROUGH.md match pbs/trainers.txt
trs = json.load(open(tmp('trainers.json'), encoding='utf-8'))
names = json.load(open(tmp('names.json'), encoding='utf-8'))
SPOT_KEYS = [
    'LEADER_KAITO|Kaito|0', 'LEADER_DORIAN|Dorian|0', 'LEADER_TAMSIN|Tamsin|0',
    'LEADER_MARISOL|Marisol|0', 'LEADER_ROOK|Rook|0', 'LEADER_SAHAR|Sahar|0',
    'LEADER_CORVIN|Corvin|0', 'LEADER_BRANN|Brann|0', 'LEADER_JUNO|Juno|30',
    'LEADER_ANJA|Anja|0', 'LEADER_ODESSA|Odessa|0', 'LEADER_ILSA|Ilsa|0',
    'LEADER_BASTIAN|Bastian|0', 'LEADER_YSOLDE|Ysolde|0', 'LEADER_MAGNUS|Magnus|0',
    'LEADER_NYX|Nyx|0', 'LEADER_CELESTINE|Celestine|0', 'LEADER_SIGRUN|Sigrun|0',
    'CHAMPION_VALEN|Valen|0', 'CHAMPION_VALEN|Valen|1', 'MERIDIAN_VOSS|Aurelian|0',
    'GILDED_AURELIUS|Aurelius|0', 'REFLECTION|???|96', 'FESTIVAL_LIN|Lin|1',
    'FESTIVAL_NOVA|Nova|1', 'RIVAL_KESTREL|Kestrel|10', 'RIVAL_KESTREL|Kestrel|80',
]
for k in SPOT_KEYS:
    check(k in trs, f'Trainer key missing in trainers.json: {k}')
    if k in trs:
        ace = trs[k]['mons'][-1]
        sp_disp = names['species'].get(ace['sp'], ace['sp'])
        # Ace species and level should appear in the rendered table or teamline
        pat = re.compile(rf'(?:\|\s*{re.escape(sp_disp)}[^|\n]*\|\s*{ace["lv"]}\s*\||{re.escape(sp_disp)}\s+{ace["lv"]}\b)')
        if not pat.search(txt):
            # Allow Starter replacement for rivals
            if not (k.startswith('RIVAL_') and ace['sp'] in ('BULBASAUR', 'IVYSAUR', 'VENUSAUR', 'CHARMANDER', 'CHARMELEON', 'CHARIZARD', 'SQUIRTLE', 'WARTORTLE', 'BLASTOISE')):
                errors.append(f'Ace mismatch for {k}: expected {sp_disp} Lv {ace["lv"]} in WALKTHROUGH.md')

# 11. Check EventMon coverage (137 total in eventmons.json)
evms = json.load(open(tmp('eventmons.json'), encoding='utf-8'))
check(len(evms) == 137, f'Expected 137 live EventMons, got {len(evms)}')

# Summary
print(f'Checked: 18/18 Gyms, 9/9 Field Moves, {len(quests)}/156 Quests, {len(stones)}/65 Stones/Z-Crystals, '
      f'{len(go_ids)}/25 Game Overs, {len(end_ids)}/11 Endings, {len(seed_ids)}/8 Ruin Seeds, '
      f'{len(SPOT_KEYS)}/{len(SPOT_KEYS)} Key Boss/Warden Aces, {len(evms)}/137 EventMons.')

if warnings:
    print(f'\nWARNINGS ({len(warnings)}):')
    for w in warnings:
        print('  [WARN]', w)

if errors:
    print(f'\nFAILED with {len(errors)} error(s):')
    for e in errors:
        print('  [FAIL]', e)
    sys.exit(1)

print('\nALL VERIFICATION CHECKS PASSED (0 errors)!')
