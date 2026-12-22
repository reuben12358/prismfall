#!/usr/bin/env python3
"""The Glass Horizon on the maps: everything of the post-game that had no event yet (Claude, 2026-12-22).

Trials 147 runs the episodes; this layer puts them where the player can walk up to them. Gemini's Quorum events
(quorum_encounters.py) carry the twenty sections with a fight, and the Registry cards' spots another thirteen. Here:
  - the other 23 sections, each with one companion who is there only while it is that section's turn
  - the thirty legends that live somewhere and had no event (glass_legend)
  - the four chains: their givers, what there is to find, and the services they open
  - the Pavilion's counter and tutor, the Sovereign Rush with Tove, and the Champion Defence
  - the Convergence Altar on 977: nothing answers there before Falk has lost, then it is section 9.5

Plainly placed, on open ground everyone can reach (the spots were picked by mapgen/reach.py's flood fill and looked at one by one).
Staging is Gemini's: move an event by changing AT, or replace one with a staged one that makes the same call and drop it
here. Every name starts with "RB Glass".

    python3 -I mapgen/layouts/story_zzz_glass_horizon.py      then build the maps it names
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL  # noqa: E402

TAG = 'glass_horizon'
SPECS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'specs')

# what: (map, x, y)
AT = {
    '9.6': (100, 41, 39),
    'JIRACHI': (120, 25, 11),
    'hearth1': (140, 66, 50),
    'mints': (140, 62, 50),
    'VICTINI': (145, 30, 8),
    'timber1': (146, 50, 33),
    'timber2': (146, 4, 10),
    'timber3': (146, 5, 56),
    'cache1': (181, 54, 25),
    'eggs': (200, 35, 23),
    'hearth3': (200, 31, 23),
    'valve1': (200, 22, 9),
    'valve2': (200, 13, 37),
    'valve3': (200, 25, 7),
    'caps': (220, 24, 19),
    'hearth2': (220, 29, 20),
    'herb1': (220, 4, 7),
    'herb2': (220, 6, 30),
    'herb3': (220, 4, 18),
    'cache3': (249, 39, 21),
    'COBALION': (263, 36, 28),
    'SUICUNE': (300, 38, 27),
    'MEW': (340, 40, 14),
    'DARKRAI': (383, 24, 8),
    'ZERAORA': (400, 80, 63),
    '1.4': (423, 17, 13),
    '5.4': (423, 21, 11),
    'HOOPA': (423, 41, 25),
    'core4': (483, 30, 26),
    'vigil4': (483, 35, 31),
    '1.1': (491, 9, 12),
    '8.1': (491, 16, 12),
    '9.1': (491, 14, 10),
    'defence': (491, 17, 12),
    'hearth4': (491, 7, 10),
    'inv1': (496, 9, 19),
    'inv2': (496, 45, 21),
    'inv3': (497, 9, 25),
    'inv4': (497, 38, 18),
    '1.2': (520, 20, 67),
    'RAIKOU': (604, 36, 30),
    'ENTEI': (613, 104, 58),
    'VOLCANION': (650, 65, 14),
    'core2': (661, 74, 51),
    '6.3': (664, 29, 45),
    'MOLTRES': (665, 38, 22),
    'HEATRAN': (666, 50, 4),
    'TERRAKION': (672, 29, 125),
    'VIRIZION': (682, 76, 57),
    'ARTICUNO': (701, 74, 113),
    'ZAPDOS': (740, 67, 23),
    '6.1': (742, 33, 14),
    'DEOXYS': (765, 45, 10),
    '5.1': (768, 32, 24),
    'CRESSELIA': (768, 5, 46),
    'MARSHADOW': (848, 4, 4),
    '5.3': (860, 46, 27),
    'CELEBI': (860, 95, 9),
    'DIANCIE': (860, 103, 55),
    'SHAYMIN': (860, 9, 59),
    'core3': (860, 5, 13),
    '4.1': (900, 14, 47),
    'core1': (970, 45, 27),
    'coretutor': (970, 24, 25),
    'vigil': (970, 28, 25),
    '2.5': (971, 38, 27),
    '4.3': (972, 39, 33),
    'cache2': (972, 48, 4),
    '3.6': (973, 20, 43),
    '7.1': (973, 23, 42),
    'counter': (973, 26, 17),
    'tutor': (973, 22, 27),
    'cache4': (974, 10, 30),
    '7.4': (975, 35, 17),
    '7.5': (975, 30, 28),
    '9.2': (975, 36, 8),
    'DIALGA': (975, 17, 35),
    'IRONLEAVES': (975, 24, 51),
    'NECROZMA': (975, 48, 11),
    'NIHILEGO': (975, 64, 26),
    'PALKIA': (975, 52, 36),
    'POIPOLE': (975, 8, 21),
    'WALKINGWAKE': (975, 48, 51),
    '9.3': (977, 24, 42),
}

HIDDEN = {'trigger': 'action', 'through': True, 'commands': []}


def page(cond, script, sprite=None, facing='down', step=False):
    p = {'cond': {'switch': 160}, 'trigger': 'action', 'move': 'fixed',
         'commands': [{'comment': 'Condition: ' + cond}, {'script': script}]}
    if sprite:
        p['graphic'] = {'sprite': sprite, 'dir': facing}
    if step:
        p['step_anime'] = True
    return p


def event(key, name, *pages):
    mid, x, y = AT[key]
    return mid, {'type': 'event', 'name': 'RB Glass ' + name, 'at': [x, y], 'pages': [dict(HIDDEN)] + list(pages)}


# --- the sections: who is waiting there -------------------------------------------------------------------------
WHO = {'1.1': ('Dorian', 'DORIAN'), '1.2': ('Juno', 'JUNO'), '1.4': ('Corvin', 'CORVIN'), '2.5': ('Maren', 'trainer_BROKER_MAREN'),
       '3.6': ('Maren', 'trainer_BROKER_MAREN'), '4.1': ('Odessa', 'ODESSA'), '4.3': ('Marisol', 'MARISOL'), '5.1': ('Ysolde', 'YSOLDE'),
       '5.3': ('Celestine', 'CELESTINE'), '5.4': ('Nyx', 'NYX'), '6.1': ('Rook', 'ROOK'), '6.3': ('Brann', 'BRANN'),
       '7.1': ('Tamsin', 'TAMSIN'), '7.4': ('Daro', 'trainer_RADICAL_DARO'), '7.5': ('Larch', 'LARCH'), '8.1': ('Orin', 'ORIN'),
       '9.1': ('Reid', 'REID'), '9.2': ('Mireya', 'trainer_QUORUM_LYRA'), '9.3': ('Dorian', 'DORIAN'), '9.6': ('Juno', 'JUNO')}


def sections():
    for k, (who, sprite) in WHO.items():
        ep, sec = k.split('.')
        yield event(k, '%s %s' % (k, who), page('glass(%s, %s)' % (ep, sec), 'pf_glass(%s, %s)' % (ep, sec), sprite))


# --- the legends -------------------------------------------------------------------------------------------------
ROAMERS = ['ARTICUNO', 'ZAPDOS', 'MOLTRES', 'DARKRAI', 'CRESSELIA', 'DIANCIE', 'SHAYMIN', 'CELEBI', 'HOOPA', 'MARSHADOW', 'RAIKOU',
           'ENTEI', 'SUICUNE', 'HEATRAN', 'VOLCANION', 'VICTINI', 'JIRACHI', 'ZERAORA', 'MEW', 'DEOXYS', 'COBALION', 'TERRAKION',
           'VIRIZION']
RIFTS = ['NIHILEGO', 'POIPOLE', 'WALKINGWAKE', 'IRONLEAVES', 'DIALGA', 'PALKIA', 'NECROZMA']


def legends():
    for sp in ROAMERS + RIFTS:
        ident = ('PG_ROAM_' if sp in ROAMERS else 'PG_') + sp
        yield event(sp, sp.capitalize(), page('glass_legend(:%s)' % ident, 'pf_glass_legend(:%s)' % ident, 'Followers/' + sp, step=True))


# --- the chains -------------------------------------------------------------------------------------------------
def find(key, name, chain, part, sprite):
    script = 'if pf_glass_find(:%s)\n  pbSetSelfSwitch(@event_id, "A", true)\nend' % chain
    mid, ev = event(key, name, page('glass_find(:%s, %d)' % (chain, part), script, sprite))
    ev['pages'].append({'cond': {'self': 'A'}, 'trigger': 'action', 'through': True, 'commands': []})
    return mid, ev


def chains():
    V, L, H = 'PG_CHAIN_VIGIL', 'PG_CHAIN_LEDGER', 'PG_CHAIN_HEARTHS'
    yield event('vigil', 'Vigil: Harlan', page('glass_chain(:%s) >= 1 && glass_chain(:%s) <= 3' % (V, V), 'pf_glass_chain(:%s)' % V, 'HARLAN'))
    # the fourth Core and the guardian it wakes: one place, one keeper
    yield event('vigil4', 'Vigil: Harlan on the terrace',
                page('glass_chain(:%s) == 4' % V, 'pf_glass_chain(:%s)' % V, 'HARLAN'),
                page('glass(8, 6)', 'pf_glass(8, 6) if !pf_glass_chain(:%s)' % V, 'HARLAN'))
    for i in range(1, 5):
        yield find('core%d' % i, 'Zygarde Core %d' % i, V, i, 'Followers/ZYGARDE_1')
    for i in range(1, 5):
        yield find('cache%d' % i, 'Siphon Cache %d guard' % i, L, i, 'trainer_DIRECTORATE_RECON')
    for key, who, sprite, part in (('hearth1', 'Marisol', 'MARISOL', 1), ('hearth2', 'Corvin', 'CORVIN', 2),
                                   ('hearth3', 'Sahar', 'SAHAR', 3), ('hearth4', 'Dorian', 'DORIAN', 4)):
        yield event(key, 'Hearth %d: %s' % (part, who), page('glass_chain(:%s) == %d' % (H, part), 'pf_glass_chain(:%s)' % H, sprite))
    for i in (1, 2, 3):
        yield find('timber%d' % i, 'Salvaged timber %d' % i, H, 1, 'Object ball')
        yield find('herb%d' % i, 'Bog-herbs %d' % i, H, 2, 'Object ball')
        yield find('valve%d' % i, 'Jammed valve %d' % i, H, 3, 'Object ball')
    for i, sprite in enumerate(('NPC 03', 'NPC 19', 'NPC 22', 'NPC 10'), 1):
        yield find('inv%d' % i, 'Gala guest %d' % i, H, 4, sprite)
    yield event('mints', 'Mint stall', page('glass_open(:mints)', 'pbMessage(_INTL("Any nature you like, love. It is all in the leaf."))\npf_mint_stall', 'NPC 04'))
    yield event('caps', 'Bottle Cap exchange', page('glass_open(:caps)', 'pf_bottle_cap_exchange', 'NPC 15'))
    yield event('eggs', 'Egg-move elder', page('glass_open(:eggmoves)', 'pbMessage(_INTL("There are things a Pokémon is born knowing, and forgets. Whose shall we wake?"))\npf_egg_move_tutor', 'NPC 19'))
    yield event('coretutor', 'Core Enforcer tutor',
                page('glass_open(:coreenforcer)', 'pbMessage(_INTL("Harlan sent you? Then show me your Zygarde.")) if !pf_core_enforcer_tutor', 'NPC 06'))


# --- the Pavilion and the title ----------------------------------------------------------------------------------
def pavilion():
    yield event('counter', 'Pavilion BP counter', page('switch(160)', 'pf_pavilion_counter', 'NPC 15'))
    yield event('tutor', 'Pavilion move tutor', page('switch(160)', 'pf_pavilion_tutor', 'trainer_LANTERN_ACOLYTE'))
    yield event('defence', 'Champion Defence: Harlan', page('glass_done(9, 6)', 'pf_champion_defence', 'HARLAN'))


# --- pages on people who stand there already ----------------------------------------------------------------------
PAGES = {
    970: {'RB Professor Larch (Registry Annex)': [
              page('glass_chain(:PG_CHAIN_ATLAS) > 0', 'pf_glass_chain(:PG_CHAIN_ATLAS)', 'LARCH'),
              page('glass(1, 6)', 'pf_glass(1, 6)', 'LARCH'), page('glass(7, 7)', 'pf_glass(7, 7)', 'LARCH')],
          'RB Broker Maren (Harbor Recon)': [page('glass_chain(:PG_CHAIN_LEDGER) > 0', 'pf_glass_chain(:PG_CHAIN_LEDGER)', 'MAREN')]},
    973: {'RB Pavilion Director Tove': [page('glass_done(9, 6)', 'pf_pavilion_rush', 'TOVE')]},
    977: {'The Convergence Altar': [
              page('!glass_done(9, 4)', 'pbMessage(_INTL("Eighteen obelisks, and one altar with nothing on it. The light above it holds still."))',
                   'pf_road_lantern_lit', step=True),
              page('glass(9, 5)', 'pf_glass(9, 5)', 'pf_road_lantern_lit', step=True)]},
}


def spec_of(mid):
    for f in sorted(glob.glob(os.path.join(SPECS, '*.yaml'))):
        if re.search(r'(?m)^id: %d$' % mid, open(f, encoding='utf-8').read()):
            return os.path.basename(f)
    raise SystemExit('glass_horizon: no spec for map %d' % mid)


def main():
    by = {}
    for gen in (sections, legends, chains, pavilion):
        for mid, ev in gen():
            by.setdefault(mid, []).append(ev)
    for mid in PAGES:
        by.setdefault(mid, [])
    for mid, evs in sorted(by.items()):
        SL.patch(spec_of(mid), mid, evs, pages=PAGES.get(mid), tag=TAG)
    print('glass_horizon: %d events and %d pages on %d maps: %s' % (
        sum(len(v) for v in by.values()), sum(len(p) for d in PAGES.values() for p in d.values()), len(by), ' '.join(map(str, sorted(by)))))


if __name__ == '__main__':
    main()
