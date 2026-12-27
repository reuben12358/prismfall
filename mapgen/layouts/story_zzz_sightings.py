#!/usr/bin/env python3
"""Ilana before you know her, and three places where the glass is thin (PF-62, PF-65; SCRIPTBOOK sections B.1 and B.2).
(Words: Gemini, 2026-12-27. Staging and wiring: Claude, 2026-12-27.)

  1  149  the sea cave (Ch1, from step 7 until Chapter 2)   a woman at the pool with her back to you, and the pool is late.   :rb_anom_1
          She doesn't see you (Chapter 2 meets you for the first time) and nobody has told you her name, so it isn't on the box. She
          doesn't say whose work it is either: that's the seal Tessa finds in Chapter 2.
  2  160  Ebbmouth, the river by the bridge (Ch3)           Ysolde, and a Shuppet whose reflection isn't keeping up.          :rb_anom_2
  3  180  Lumen, the fountain (Ch4, until the blackout)     Ilsa, and a Pidove that turns right while the water turns left.    :rb_anom_3
  -  220  Mirefen's east boardwalk (from Badge 6)           Ilana again, on her own time. On the only way out of town.         :rb_ilana_ch6_seen

The three sightings are optional and beside the road; seeing two of them is Route III's gate (PROPOSAL section 3), and nothing reads them
yet except one line each: Ysolde has the kettle on (Ch14), Ilsa's bells have gone flat (Ch12). Ilana's other two early scenes are
inside their chapters: the vault (story_reboot_ch4.py) and the bridge (story_reboot_ch8.py). Everybody here is named by what you can see of them
until somebody has said who they are.

    cd mapgen && python3 -I layouts/story_zzz_sightings.py && python3 -I build.py 149 160 180 220 --no-preview
    Test: tools/harness/run_who_you_become.rb
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, SE, MV, page, ev
from story_reboot_ch13 import FLASH, GONE, TURN
from story_zzz_early_faces import spec_of

TAG = 'sightings'
BLANK = page([])


def ch(n): return {'var': ['STORY_CHAPTER', n]}
def step(var, n): return {'var': [var, n]}
def SAID(who, expr, name, text): return '\\pf[%s,%s]%s: %s' % (who, expr, name, text)
def SCROLL(x, y, speed=4): return S('pbScrollMapTo(%d, %d, %d)' % (x, y, speed))


HOME = S('pbScrollMapToPlayer(4)')


def there(name, at, sprite, d, start, until, flag, cmds=None, trigger='action', through=True, opacity=255, step_anime=False):
    """somebody or something that's there from `start` until `until`, or until it has been seen"""
    look = [{'comment': 'Condition: !map_flag(:%s)' % flag}] + (cmds or [])
    return ev(name, at, BLANK, page(look, sprite, d, cond=start, trigger=trigger, through=through, opacity=opacity, step=step_anime), page([], cond=until))


def spots(base, tiles, start, until, flag, scene):
    return [there('%s %d' % (base, i + 1), t, '', 'down', start, until, flag, scene, trigger='touch') for i, t in enumerate(tiles)]


# ---- 1: the sea cave ------------------------------------------------------------------------------------------------------------
def sea_cave():
    ILA, GAR, KRA, RIP = 'RB Woman (sea cave pool)', 'RB Gardevoir (sea cave pool)', 'RB Krabby (sea cave pool)', 'RB Ripple (sea cave pool)'
    WHO, at7, two = 'Woman at the Pool', step('RB_CH1_STEP', 7), ch(2)
    scene = [IF('!pfm?(:rb_anom_1)', [
        S('pfm_set(:rb_anom_1)'), SCROLL(22, 20), {'wait': 6},
        SE('Cries/KRABBY'), MV(KRA, ['through_on', 'dir_fix_on', {'speed': 5}, 'left', 'wait 4', 'left', 'dir_fix_off']), {'wait': 14},
        SAID('ILANA', 'serious', WHO, "...Still pulling west. Forty years cold, and this pool's reflection lags half a beat."),
        MV(RIP, ['through_on', {'speed': 2}, 'left']), {'wait': 8},
        SAID('ILANA', 'sad', WHO, "If the cracks are already reaching the coast, home doesn't have five winters left."),
        {'wait': 14},
        SAID('ILANA', 'neutral', WHO, "One pool isn't proof. I'll take the next reading in the wood."),
        TURN(GAR, 'down'), {'wait': 6}, SE('Anim/Teleport'), FLASH(230, 230, 255, 120, 8), GONE(GAR, wait=False), GONE(ILA), {'waitmove': True}, {'wait': 12}, HOME,
        S('$game_map.need_refresh = true')])]
    return [there(ILA, (25, 20), 'ILANA', 'right', at7, two, 'rb_anom_1'), there(GAR, (25, 19), 'Followers/GARDEVOIR', 'right', at7, two, 'rb_anom_1', step_anime=True),
            there(KRA, (24, 22), 'Followers/KRABBY', 'right', at7, two, 'rb_anom_1', step_anime=True), there(RIP, (28, 20), 'pf_hush_ripple', 'down', at7, two, 'rb_anom_1', step_anime=True)] + \
        spots('RB Sea cave pool', [(21, y) for y in range(18, 24)] + [(x, 18) for x in range(22, 27)], at7, two, 'rb_anom_1', scene)


# ---- 2: Ebbmouth, below the bridge ------------------------------------------------------------------------------------------------
def ebbmouth():
    YSO, SHU, RIP = 'RB Veiled woman (Ebbmouth)', 'RB Shuppet (Ebbmouth)', 'RB Ripple (Ebbmouth)'
    WHO, three, four = 'Veiled Woman', ch(3), ch(4)
    scene = [IF('!pfm?(:rb_anom_2)', [
        S('pfm_set(:rb_anom_2)'),
        SE('Bell'), {'wait': 10}, MV(RIP, ['through_on', {'speed': 2}, 'up 2'], wait=False), {'wait': 14}, SE('Cries/SHUPPET'), MV(SHU, [{'jump': [0, 0]}, 'turn_up', 'wait 4', 'turn_right']),   # against the ebb
        TURN(YSO, 'face_player'),
        SAID('YSOLDE', 'neutral', WHO, "Mind where your shadow falls. This water is mirroring a bell-tower behind the glass."),
        TURN(YSO, 'right'), {'wait': 8},
        SAID('YSOLDE', 'sad', WHO, "Even a stray Shuppet can hear it thinning. Listen. Can you hear the hum under the ebb?"),
        {'wait': 30}, TURN(YSO, 'face_player'),
        SAID('YSOLDE', 'happy', WHO, "Ah... you did tilt your head. Most mainlanders walk right past. May I have your name?"),
        SAID('YSOLDE', 'neutral', WHO, "\\PN. Step softly when you reach Antumbra. My hospice always keeps a kettle on."),
        MV(SHU, ['through_on', 'up', 'left', 'up 3', {'opacity': 0}], wait=False), MV(YSO, ['through_on', {'speed': 3}, 'left', 'up 2', 'left 4', {'opacity': 0}]), {'waitmove': True},
        S('$game_map.need_refresh = true')])]
    return [there(YSO, (29, 31), 'YSOLDE', 'right', three, four, 'rb_anom_2', scene, through=False),
            there(SHU, (30, 32), 'Followers/SHUPPET', 'right', three, four, 'rb_anom_2', step_anime=True), there(RIP, (31, 32), 'pf_hush_ripple', 'down', three, four, 'rb_anom_2', step_anime=True)] + \
        spots('RB Ebbmouth water', [(28, 31), (28, 32), (29, 30), (28, 30)], three, four, 'rb_anom_2', scene)


# ---- 3: Lumen, the fountain ---------------------------------------------------------------------------------------------------------
def lumen():
    ILS, PID, REF, RIP = 'RB Woman in earmuffs (Lumen)', 'RB Pidove (Lumen)', 'RB Pidove in the water (Lumen)', 'RB Ripple (Lumen)'
    WHO, four, dark = 'Woman in Earmuffs', ch(4), step('RB_CH4_STEP', 2)
    scene = [IF('!pfm?(:rb_anom_3)', [
        S('pfm_set(:rb_anom_3)'),
        SE('Cries/PIDOVE'), MV(PID, ['through_on', 'turn_right', 'right', {'jump': [0, 0]}], wait=False), {'wait': 18}, SE('Anim/Ice2'), MV(REF, ['through_on', 'turn_left', 'left', {'jump': [0, 0]}]), {'waitmove': True}, {'wait': 10},
        SAID('ILSA', 'shocked', WHO, "...Too loud. Every tram, every neon wire, and underneath it all, a pane cracking twice."),
        TURN(ILS, 'face_player'), {'wait': 8},
        SAID('ILSA', 'neutral', WHO, "You saw it too, didn't you? That Pidove turned east, and its reflection went west."),
        SAID('ILSA', 'surprised', WHO, "Wait. Your mind isn't shouting like the rest of this square. Who are you, circuit runner?"),
        SAID('ILSA', 'neutral', WHO, "\\PN... I'll remember that cadence. When Lucent's bells go flat, come find me."),
        SE('Cries/PIDOVE'), MV(PID, [{'speed': 5}, 'up 3', 'right 4', {'opacity': 0}], wait=False), GONE(REF, wait=False), MV(ILS, ['through_on', 'left 5', {'opacity': 0}]), {'waitmove': True},
        S('$game_map.need_refresh = true')])]
    return [there(ILS, (44, 18), 'ILSA', 'up', four, dark, 'rb_anom_3', scene, through=False), there(PID, (45, 18), 'Followers/PIDOVE', 'up', four, dark, 'rb_anom_3', step_anime=True),
            there(RIP, (45, 16), 'pf_hush_ripple', 'down', four, dark, 'rb_anom_3', step_anime=True), there(REF, (45, 16), 'Followers/PIDOVE', 'down', four, dark, 'rb_anom_3', opacity=120, step_anime=True)] + \
        spots('RB Lumen fountain', [(43, 18), (43, 19), (44, 19), (45, 19), (46, 18), (46, 19)], four, dark, 'rb_anom_3', scene)


# ---- Mirefen: she's off the clock -------------------------------------------------------------------------------------------------------
def mirefen():
    ILA, COU, CRA, BOA = 'RB Ilana (boardwalk)', 'RB Courier (boardwalk)', 'RB Crate (boardwalk)', 'RB Skiff (boardwalk)'
    won, eight = step('RB_CH6_STEP', 4), ch(8)
    scene = [IF('!pfm?(:rb_ilana_ch6_seen)', [
        S('pfm_set(:rb_ilana_ch6_seen)'), S('$game_player.turn_generic(6)'), SE('GUI storage put down'), MV(CRA, [{'jump': [0, 0]}]), {'wait': 8},
        N('Gale Post Courier', "Signed and tallied, ma'am. Coal vouchers and dry wool, straight through Gate B to Gravenmoor."),
        P('ILANA', 'neutral', "Keep it off the customs log. My aunt's roof leaks worse every November. Move."),
        SE('GUI storage pick up'), GONE(CRA), MV(COU, ['through_on', 'right 2', {'opacity': 0}]), {'wait': 8},
        MV(ILA, ['turn_right', 'wait 14', 'face_player']), {'wait': 10},
        P('ILANA', 'deadpan', "Still staring, \\PN? Even fixers pay rent. Take a good look at the tag if you like."),
        P('ILANA', 'serious', "Ever priced dry birch behind the glass in January? Three weeks' wages buys one warm room."),
        P('ILANA', 'neutral', "Corvin patches lungs one bed at a time. Orin's building a stove that doesn't go out."),
        P('ILANA', 'deadpan', "Get out of the mire before dusk. Next time we cross paths, I won't be off the clock."),
        MV(ILA, ['through_on', 'up 4', {'opacity': 0}]), S('$game_map.need_refresh = true')])]
    return [there(ILA, (40, 18), 'ILANA', 'right', won, eight, 'rb_ilana_ch6_seen'), there(COU, (41, 18), 'pf_galepost_courier', 'left', won, eight, 'rb_ilana_ch6_seen'),
            there(CRA, (41, 17), 'pf_road_crate', 'down', won, eight, 'rb_ilana_ch6_seen'), there(BOA, (40, 19), 'pf_mirefen_barge', 'left', won, eight, 'rb_ilana_ch6_seen', step_anime=True)] + \
        spots('RB East boardwalk', [(37, y) for y in (16, 17, 18)], won, eight, 'rb_ilana_ch6_seen', scene)


MAPS = {149: sea_cave, 160: ebbmouth, 180: lumen, 220: mirefen}


def main():
    for mid, make in sorted(MAPS.items()): SL.patch(spec_of(mid), mid, make(), tag=TAG)
    print('story_zzz_sightings: 3 sightings and the boardwalk on %s' % ', '.join(map(str, sorted(MAPS))))


if __name__ == '__main__':
    main()
