"""stages.py - what a map's `segment` (design/maps.json) means.

Segments number the stretches of the story by the gym order: a stretch is walked holding `segment` badges and leads to
gym segment + 1 (Saltmere 0 -> Dorian's Gym 1, Briarwick 1 -> Tamsin's Gym 2 ... Ironreach 7 -> Kaito's Gym 8,
Verdance 8 -> Juno's Gym 9). The 2026-12-07 reboot had put Kaito's Gym 1 in Ferrow's Landing ahead of the rest; on
2026-12-14 Reuben moved him back to Ironreach as Gym 8 and made Dorian Gym 1 (cap 25), so segments mean badges held
again. Acts follow design/CHAPTER_BEATS.md and maps.json's `act`: I = segments 0-3 (Ferrow's Landing to Lumen),
II = 4-7 (Duneholt to Ironreach), III = 8-11 (Verdance to Lucent), IV = 12-15 (Cragholm to Underveil),
V = 16-18 (Gloaming, Wyrmrest, the Festival), 19 = post-game.
"""
GYM_CAPS = [25, 30, 35, 40, 44, 48, 52, 55, 59, 63, 67, 70, 74, 78, 82, 85, 88, 90]
FESTIVAL_CAP, POSTGAME_CAP, POSTGAME = 95, 100, 19
ACTS = {1: 'Act I', 2: 'Act II', 3: 'Act III', 4: 'Act IV', 5: 'Act V', 6: 'post-game'}


def next_gym(seg):
    """the gym (1-18) the stretch leads to; 19 = the Festival, 20 = post-game"""
    if seg is None or seg >= POSTGAME: return 20
    if seg >= 18: return 19
    return seg + 1


def badges_held(seg):
    """the badges a player normally holds in that stretch"""
    if seg is None or seg >= POSTGAME: return 18
    return seg


def stage_for_badges(k):
    """the first stretch in which a player holds k badges"""
    for s in range(0, POSTGAME + 1):
        if badges_held(s) >= k: return s
    return POSTGAME


def act_of(seg):
    """1-5, 6 = post-game"""
    if seg is None or seg >= POSTGAME: return 6
    return 1 if seg <= 3 else 2 if seg <= 7 else 3 if seg <= 11 else 4 if seg <= 15 else 5


def cap_for(seg):
    """the level cap in that stretch: the next gym's"""
    g = next_gym(seg)
    if g >= 20: return POSTGAME_CAP
    if g == 19: return FESTIVAL_CAP
    return GYM_CAPS[g - 1]


def first_stage_of_act(act):
    return {1: 0, 2: 4, 3: 8, 4: 12, 5: 16, 6: 19}[act]
