#!/usr/bin/env python3
"""layouts/story_act5_reboot.py — 2026-12-07 Story Reboot & Act V / Post-Game Milestones Layer.
Idempotently injects/updates reboot events by name onto their canon maps:
  - 260 Ironreach (39, 30): Warden Kaito (Ironreach Conclave host, Ch8)
  - 340 Lucent Athenaeum Quarter (40, 33): Warden Kaito (Marrowgate 80-hour delayed reveal, Ch12)
  - 499 Festival Grounds (32, 28): Warden Kaito (Lv 95 Veteran Festival Rematch w/ Mega Lucario)
  - 483 Upper Crownhaven Basilica Close (29, 28): Champion Cap 100 & Post-Game Herald
"""
import os
import sys
import yaml

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC_DIR = os.path.join(HERE, 'specs')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL


def _upsert(spec_file, events):
    # [Claude 2026-12-13] in place (storylayer.upsert_in_place): replacing by delete-and-append moved these events to
    # the end of the list on every re-run, renumbering the events after them, and re-dumped the whole spec.
    path = os.path.join(SPEC_DIR, spec_file)
    mid = int(spec_file.split('_')[0])
    if SL.upsert_in_place(path, mid, events):
        print(f'  [story_act5_reboot] updated {spec_file}: {len(events)} event(s)')


def apply():
    # 1. Ch8 Ironreach Conclave — Warden Kaito Ren (260)
    _upsert('260_ironreach.yaml', [{
        'type': 'event',
        'name': 'Warden Kaito (Conclave)',
        'at': [39, 30],
        'pages': [{
            'graphic': {'sprite': 'KAITO', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': (
                'if $game_variables[102].to_i < 8\n'
                '  pbMessage(_INTL("\\\\pf[KAITO,happy]Kaito: Good to see you on the Ironreach ridge! Keep earning those seals — we\'ll meet again at the Conclave."))\n'
                'else\n'
                '  pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: You\'ve come a long way since Ferrow\'s Landing, rookie. Sawk remembers your stance."))\n'
                '  pbMessage(_INTL("\\\\pf[KAITO,sad]Kaito: The Ironreach Conclave was supposed to hold all seven kingdoms together. Ten years ago at Marrowgate, I signed a paper I shouldn\'t have."))\n'
                '  pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: When you reach Lucent\'s Athenaeum, ask Ilsa about the Marrowgate ledger. I\'ll meet you there and tell you the whole truth."))\n'
                '  pfm_set(:kaito_conclave_met) if defined?(pfm_set)\n'
                'end'
            )}],
        }],
    }])

    # 2. Ch12 Lucent Athenaeum Quarter — Kaito's Marrowgate Bombshell (340)
    _upsert('340_lucent_athenaeum_quarter.yaml', [{
        'type': 'event',
        'name': 'Warden Kaito (Marrowgate Reveal)',
        'at': [40, 30],
        'pages': [{
            'graphic': {'sprite': 'KAITO', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': (
                'if $game_variables[102].to_i < 12\n'
                '  pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: I\'m checking the old Accord ledgers at the Athenaeum. Come find me once you\'ve weathered Odessa\'s storm."))\n'
                'else\n'
                '  pbMessage(_INTL("\\\\pf[KAITO,sad]Kaito: Ten years ago at Marrowgate, Meridian demanded an Accord Warden certify the Quarantine seal on Ferrow\'s ferry."))\n'
                '  pbMessage(_INTL("\\\\pf[KAITO,sad]Kaito: I moved my dojo to Ferrow\'s Landing so I could watch the harbour every day. I swore no rookie stepping off that pier would face the League unprepared."))\n'
                '  pbMessage(_INTL("\\\\pf[KAITO,happy]Kaito: You outgrew my rookie rack ten badges ago. Meet me at Crownhaven\'s Festival Grounds — no holding back, full veteran six!"))\n'
                '  pfm_set(:kaito_marrowgate_told) if defined?(pfm_set)\n'
                'end'
            )}],
        }],
    }])

    # 3. Ch20 Festival Grounds — Kaito Veteran Lv 95 Rematch (499)
    _upsert('499_festival_grounds_court_of_eight_pavilions.yaml', [{
        'type': 'event',
        'name': 'Warden Kaito (Festival Veteran)',
        'at': [32, 28],
        'pages': [{
            'graphic': {'sprite': 'KAITO', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': (
                'if $game_self_switches[[499, @event_id, "A"]]\n'
                '  pbMessage(_INTL("\\\\pf[KAITO,happy]Kaito: From your first shaky stance on Ferrow\'s timber deck to standing here with eighteen seals on your coat—look at the road under your boots, \\\\PN."))\n'
                'else\n'
                '  pbMessage(_INTL("\\\\pf[KAITO,happy]Kaito: Remember those five red Poké Balls I put back on the rack in Ferrow\'s Landing?"))\n'
                '  pbMessage(_INTL("\\\\pf[KAITO,neutral]Kaito: No swaps today. Full Level 95 veteran six — Sawk, Mega Lucario, and the whole dojo behind them!"))\n'
                '  if pbConfirmMessage(_INTL("Challenge Warden Kaito\'s full Level 95 Veteran Team?"))\n'
                '    setBattleRule("field", :COLOSSEUM) if defined?(FieldEffects)\n'
                '    if TrainerBattle.start(:LEADER_KAITO, "Kaito", 96)\n'
                '      $game_self_switches[[499, @event_id, "A"]] = true\n'
                '      $game_map.need_refresh = true\n'
                '      pbMessage(_INTL("\\\\pf[KAITO,happy]Kaito: Hahaha! What a bout! Take this Focus Sash — you\'ll want it against Valen\'s Level 100 squad!"))\n'
                '      pbReceiveItem(:FOCUSSASH)\n'
                '    end\n'
                '  end\n'
                'end'
            )}],
        }],
    }])

    # 4. Cap 100 Post-Game Herald on Upper Crownhaven Basilica Close (483)
    _upsert('483_upper_crownhaven_basilica_close.yaml', [{
        'type': 'event',
        'name': 'Champion Post-Game Herald',
        'at': [29, 28],
        'pages': [{
            'graphic': {'sprite': 'NPC 14', 'dir': 'down'},
            'trigger': 'action',
            'move': 'fixed',
            'commands': [{'script': (
                'if $game_switches[160]\n'
                '  pbMessage(_INTL("Champion Herald: Hail Velmora\'s Champion! Your League Level Cap is permanently unlocked to Level 100!"))\n'
                '  pbMessage(_INTL("Champion Herald: Return to the Altar Stage for the 18-Plate Arceus Convergence, visit the Concordance Spire, or honour Zygarde at the Memorial Garden."))\n'
                '  if !(pfm?(:pg_zygarde_cg_seen) rescue false)\n'
                '    pfm_set(:pg_zygarde_cg_seen) if defined?(pfm_set)\n'
                '    pf_story_cg("cg_pg_zygarde_memorial", hold_frames: 90) if defined?(pf_story_cg)\n'
                '  end\n'
                'else\n'
                '  pbMessage(_INTL("Festival Herald: All entrants compete at Level Cap 95 — and Sovereign Valen awaits in the Grand Final at Level 100. Become Champion to unlock Level 100!"))\n'
                'end'
            )}],
        }],
    }])


if __name__ == '__main__':
    apply()
