"""Kaito's Accord Proving Ring is a dojo again, not Gym 1 (2026-12-14).

Reuben: "move kaito back to wherever he was and put dorian as the first gym leader with the cap being 25". Kaito's
seal is Gym 8 again, at the Ironreach gym (270-274, story_ch9.py); Dorian, in Saltmere, is Gym 1. The 12-07 reboot
had made map 111 (Ferrow's Landing) Kaito's Gym 1: Gemini's "Warden Kaito Ren" event there (layouts/kaito_gym1_dojo.py)
fights `Prismfall.gym_battle(1)` and awards badge 1, which is now Dorian's.

This layer lays one page over that event, by name, tagged, without touching the layout. Kaito still trains in his
ring (the Ch1 sakuga, the Stance of the Belt quest, the dojo envoys are unchanged) and offers the same fight as an
optional spar: his rookie team, [LEADER_KAITO,Kaito,20] / 120 / 220 (the reboot's Gym 1 teams, Lv 15-20), with the
same veteran swap, "canLose" (losing costs nothing), TM08 Bulk Up for the win, once. No badge, no cap line.
An Act I fight, so Cap Lock leaves it as built. The lines are functional; Gemini is welcome to rewrite them (edit the
lists below, not the spec).

It also puts back Larch's Chapter 2 send-off on Ferrow's Landing (100) as the script has it (story_early.SENDOFF, the
lines before the reboot): "Saltmere's first", not "Start right here in the Landing". Map 100's events are seated by
its layout from story_early, which this run doesn't redo, so the three reboot lines are swapped where they stand.

Re-runnable (tools/rerun_story_layers.sh).
"""
import glob, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_early import P, N, S, IF, page, SENDOFF

TAG = 'kaito_spar'
MID = 111
SPEC = os.path.basename(glob.glob(os.path.join(SL.HERE, 'specs', '%d_*.yaml' % MID))[0])
KAITO = 'Warden Kaito Ren'
WON = 'pfm?(:kaito_rookie_spar)'

OFFER = [
    P('KAITO', 'neutral', "No seal from me here. The Accord's first is Warden Dorian's, in Saltmere."),
    N('Kaito', "Mine waits in Ironreach, at the bottom of the Pit."),
    N('Kaito', "But a ring's a ring. Want a spar with my rookies?"),
]
SPAR = [
    P('KAITO', 'neutral', "Five veterans step back. Five young trainees step in — except Sawk. He wants to see if you stand back up."),
    S('PrismfallCutscenes.kaito_veteran_swap(@event_id) if defined?(PrismfallCutscenes) && '
      'PrismfallCutscenes.respond_to?(:kaito_veteran_swap)'),
    IF('setBattleRule("canLose"); setBattleRule("field", :COLOSSEUM); TrainerBattle.start(:LEADER_KAITO, "Kaito", 20)', [
        P('KAITO', 'happy', "Well fought, challenger! Even Riolu couldn't take its eyes off your Aura."),
        S('pbReceiveItem(:TM08)'),
        P('KAITO', 'neutral', "TM08 — Bulk Up. Breathe in, root your feet, and hold your stance."),
        S('pfm_set(:kaito_rookie_spar)'),
    ], [
        P('KAITO', 'happy', "Good stance! You stood right back up — that's what counts."),
    ]),
]
AFTER = [
    P('KAITO', 'neutral', "Good stance, challenger. Keep standing up — you're going to need it on the road north."),
    N('Kaito', "My seal's in Ironreach. Come find it when you've got seven."),
]


REBOOT_SENDOFF = [   # what the 2026-12-07 reboot had Larch say (story_early.py before 2026-12-14)
    P('LARCH', 'neutral', "Eighteen gyms. Start right here in the Landing — Kaito Ren's Accord Proving Ring is down on the east lane.", '', 'Larch (sendoff)'),
    P('LARCH', 'neutral', "Fighting-type, fair into every starter, level cap twenty. Earn Kaito's seal first, then take the coastal road to Saltmere.", '', 'Larch (sendoff)'),
    P('LARCH', 'neutral', 'Dorian Pell\'s Playhouse is Gym Two — six Pokémon, Meloetta and all. He\'ll call you "darling" and mean it about a third of the time.', '', 'Larch (sendoff)'),
]


def sendoff():
    spec = os.path.basename(glob.glob(os.path.join(SL.HERE, 'specs', '100_*.yaml'))[0])
    mapping = {REBOOT_SENDOFF[0]: SENDOFF[:2], REBOOT_SENDOFF[1]: [], REBOOT_SENDOFF[2]: []}
    hits = SL.replace_lines(spec, 100, mapping, TAG)
    print('map 100: Larch\'s send-off as the script has it (%d line(s) swapped)' % sum(hits.values()))


def main():
    sendoff()
    talk = [IF(WON, AFTER, OFFER + [IF('pbConfirmMessage(_INTL("Spar with Kaito\'s rookies?"))', SPAR,
                                       [N('Kaito', "Any time. The ring's open.")])])]
    kaito = page(talk, 'trainer_LEADER_KAITO', 'down')
    n = SL.patch(SPEC, MID, [], {KAITO: [kaito]}, TAG)
    print('map %d: Kaito\'s ring is a dojo; his rookies are an optional spar (%d events on the map)' % (MID, n))


if __name__ == '__main__':
    main()
