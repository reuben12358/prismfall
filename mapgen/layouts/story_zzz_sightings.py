#!/usr/bin/env python3
"""Ilana before you know her, and the places where the glass is thin (PF-62, PF-65, PF-77; SCRIPTBOOK sections B.1 and B.2).
(Words: Gemini, 2026-12-27 and 28. Staging and wiring: Claude, 2026-12-27 and 28.)

  1  149  the sea cave (Ch1, from step 7 until Chapter 2)   a woman at the pool with her back to you, and the pool is late.   :rb_anom_1
          She doesn't see you (Chapter 2 meets you for the first time) and nobody has told you her name, so it isn't on the box. She
          doesn't say whose work it is either: that's the seal Tessa finds in Chapter 2.
  2  160  Ebbmouth, the river by the bridge (Ch3)           Ysolde, and a Shuppet whose reflection isn't keeping up.          :rb_anom_2
  3  180  Lumen, the fountain (Ch4, until the blackout)     Ilsa, and a Pidove that turns right while the water turns left.    :rb_anom_3
  -  220  Mirefen's east boardwalk (from Badge 6)           Ilana again, on her own time. On the only way out of town.         :rb_ilana_ch6_seen
  -  641  Lake Sallow, the neck of the shore road (Ch7)     Ilana, her Gardevoir and a Maschiff with a burn. The only way on.  :rb_ilana_ch7_sallow
  4  681  Prism Falls, the foot of the stairs (Ch9)         the middle fall runs upward, and Tessa sees it too.                :rb_anom_prism

The first three sightings are optional and beside the road; the fourth is on the way the story sends you. Route III's gate is two of the
first three (REVIEW 92; design/V8_SPEC.md section 2). Route III isn't built and nothing reads the gate. The sightings are read in
one line each: Ysolde has the kettle on (Ch14), Ilsa's bells have gone flat (Ch12). Ilana's other two early scenes are
inside their chapters: the vault (story_reboot_ch4.py) and the bridge (story_reboot_ch8.py). Everybody here is named by what you can see of them
until somebody has said who they are.

    cd mapgen && python3 -I layouts/story_zzz_sightings.py && python3 -I build.py 149 160 180 220 641 681 --no-preview
    python3 -I layouts/story_zzz_sightings.py --squares 641         can the scenes on that map still be walked? (after a redraw)
    Test: tools/harness/run_who_you_become.rb
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, SE, MV, page, ev
from story_reboot_ch13 import BUBBLE, FLASH, GONE, SHAKE, TURN, WALK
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


# ---- Lake Sallow: a Maschiff with a burn --------------------------------------------------------------------------------------------------
# She has the cuff, the dog has the cuff, and Gardevoir has the water. The neck of the shore road is the only way to Ashkaar: three squares wide
# since the lake was drawn again (it was the top of a walkway; on the new shore you could walk past that, and a lamp stood on your mark).
def lake_sallow():
    ILA, GAR, MAS = 'RB Ilana (Lake Sallow)', 'RB Gardevoir (Lake Sallow)', 'RB Maschiff (Lake Sallow)'
    seven, eight, flag = ch(7), ch(8), 'rb_ilana_ch7_sallow'
    scene = [IF('!pfm?(:%s)' % flag, [
        S('pfm_set(:%s)' % flag),
        SE('Cries/MASCHIFF'), MV(MAS, ['dir_fix_on', {'jump': [0, 0]}, 'dir_fix_off']), {'wait': 8},
        P('ILANA', 'angry', "Ow! Let go of my cuff, you stubborn mutt, my Gardevoir is trying to wash the sulfur off!"),
        TURN(ILA, 'left'), SE('Cries/GARDEVOIR'), MV(GAR, [{'jump': [0, 0]}, 'turn_right']), {'wait': 10},
        P('ILANA', 'sad', "Don't give me that look. We're due in Ashkaar in forty minutes and I'm ankle-deep in ash."),
        BUBBLE(GAR, 4), {'wait': 12}, TURN(ILA, 'face_player'), {'wait': 12},
        P('ILANA', 'deadpan', "...Of course it's you. Don't smirk, \\PN. Hold its scruff while she cools the burn."),
        *WALK(60, 15, 'up'), TURN(ILA, 'left', wait=False), TURN(MAS, 'down'), {'wait': 8},
        SE('Anim/Water2'), MV(GAR, ['step_anime_on', 'wait 10', 'step_anime_off']), SE('Anim/HealBell'), FLASH(200, 230, 255, 110, 10), {'wait': 14},
        SE('Cries/MASCHIFF'), MV(MAS, ['through_on', {'jump': [0, 0]}, {'speed': 5}, 'up', 'right 4', {'opacity': 0}]), {'wait': 10},
        MV(GAR, ['face_player', {'jump': [0, 0]}]), {'wait': 8}, TURN(ILA, 'face_player'),
        P('ILANA', 'neutral', "She likes you. Terrible judgment."),
        N('Ilana', "She drags home every limping stray between here and the glass."),                  # one box of theirs in two: 96 without its dash
        TURN('player', 'right'),
        P('ILANA', 'deadpan', "Here. Full Heal. No Directorate stamp, no ledger entry. Pretend we never stopped here."),
        S('pbReceiveItem(:FULLHEAL)'),
        MV(GAR, ['through_on', 'right', 'up 4', {'opacity': 0}], wait=False), {'wait': 16}, MV(ILA, ['through_on', 'left', 'up 4', {'opacity': 0}]), {'waitmove': True},
        S('$game_map.need_refresh = true')])]
    return [there(ILA, (61, 14), 'ILANA', 'left', seven, eight, flag), there(GAR, (59, 14), 'Followers/GARDEVOIR', 'left', seven, eight, flag),
            there(MAS, (60, 14), 'Followers/MASCHIFF', 'right', seven, eight, flag, step_anime=True)] + \
        spots('RB Lake Sallow shore', [(x, 17) for x in (59, 60, 61)], seven, eight, flag, scene)


# ---- 4: Prism Falls ------------------------------------------------------------------------------------------------------------------------
# Tessa ran on ahead out of the Rootdeep and has stopped at the water. The fall is the map's own, played backwards (Cutscenes 027).
def prism_falls():
    TES, RIP, flag = 'RB Tessa (Prism Falls)', 'RB Ripple (Prism Falls)', 'rb_anom_prism'
    start, until = step('RB_CH9_STEP', 1), step('RB_CH9_STEP', 2)
    up = lambda x: MV(TES, ['through_on', {'speed': 5}, 'left %d' % (43 - x), 'up 5', {'opacity': 0}])
    scene = [IF('!pfm?(:%s)' % flag, [
        S('pfm_set(:%s)' % flag),
        TURN('player', 'right'), SE('Bell'), SHAKE(2, 4, 18), BUBBLE(TES), {'wait': 12},
        SCROLL(61, 25, 5), {'waitmove': True}, {'wait': 14},
        SE('Anim/Water2'), S('pf_falls_up(57, 66, 2.0)'), {'wait': 40}, SE('Anim/Water2'), {'wait': 14},
        P('TESSA', 'shocked', "Hold on, stop! Did the middle waterfall just run UPWARD for two seconds?!"),
        S('pbScrollMapToPlayer(5)'), {'waitmove': True}, TURN(TES, 'down'), {'wait': 16}, TURN(TES, 'face_player'), {'wait': 8},
        P('TESSA', 'serious', "My reflection didn't blink when I did. That's the glass behind Elowen, isn't it?"),
        P('TESSA', 'sad', "Whatever Orin's pulling out of these Plates, it's cracking walls we can't even see yet."),
        IF('$game_player.x >= 37', [up(35)], [up(38)]),
        S('$game_map.need_refresh = true')])]
    return [there(TES, (43, 28), 'TESSA', 'right', start, until, flag), there(RIP, (44, 28), 'pf_hush_ripple', 'down', start, until, flag, step_anime=True)] + \
        spots('RB Prism Falls stairs', [(x, 27) for x in (35, 36, 37, 38)], start, until, flag, scene)


MAPS = {149: sea_cave, 160: ebbmouth, 180: lumen, 220: mirefen, 641: lake_sallow, 681: prism_falls}


# What these scenes stand on, and those of the chapters' own that lie across the only way on: every square somebody walks, and a trigger nobody can get past. {map: [(squares, trigger, from, to)]}
SQUARES = {
    160: [([(x, y) for x in (23, 24) for y in range(29, 38)] + [(24, 38)], [(25, y) for y in (37, 38, 39, 40, 41, 42, 44)], (28, 41), (46, 14))],                    # Reid and Mila, off the pier (story_reboot_ch3.py)
    240: [([(27, y) for y in range(27, 33)] + [(28, y) for y in range(31, 37)] + [(26, 36), (27, 36)], [(x, 32) for x in range(25, 30)], (28, 35), (21, 4))],            # Mila on the stair (story_reboot_ch7.py)
    340: [([(35, 17), (34, 17), (36, 17), (35, 18), (34, 18)], [(34, 17), (36, 17), (35, 18)], (30, 23), (35, 17)),                    # Ilsa and the boot (story_reboot_ch12.py)
          ([(x, 22) for x in (33, 34, 35, 36)] + [(x, 23) for x in range(28, 36)], [(x, 22) for x in (33, 34, 35, 36)], (35, 17), (44, 24))],                       # Roman at the foot of the steps
    363: [([(x, 20) for x in range(21, 28)] + [(24, 21), (25, 21), (26, 21)] + [(26, y) for y in range(17, 21)] + [(x, 17) for x in range(26, 31)], [(x, 20) for x in range(21, 28)], (24, 9), (39, 45))],      # Tessa (story_reboot_ch13.py)
    380: [([(41, y) for y in range(56, 62)] + [(44, 62)], [(x, 61) for x in (40, 41, 42, 43)], (42, 66), (42, 48)),                      # Juno at the gate (story_reboot_ch14.py)
          ([(x, 39) for x in range(64, 70)] + [(x, 38) for x in range(64, 70)] + [(65, 37)], [(64, 40), (65, 40), (66, 40), (69, 38), (69, 39)], (42, 66), (65, 37)),      # Aunt Mara
          ([(x, 38) for x in (65, 66, 67, 68)], [(64, 40), (65, 40), (66, 40), (69, 38), (69, 39)], (82, 24), (65, 37)),                   # and by the other way in
          ([(x, 25) for x in range(41, 51)] + [(x, 24) for x in range(42, 46)] + [(41, 23), (46, 23)], [(x, 23) for x in (42, 43, 44, 45)], (43, 16), (82, 24))],          # the bells
    # Mila and Roman at the Works, from the west, the yard and the hill (story_reboot_ch15.py). The first three of the way in are the barricades
    400: [([(66, 35), (67, 35), (67, 36), (67, 37), (67, 38), (68, 38), (68, 39), (68, 40)], [(63, 34), (64, 34), (68, 34), (63, 35), (63, 36), (68, 35), (68, 36), (68, 37), (67, 38)], s, (66, 36)) for s in ((52, 34), (71, 46), (62, 28))],
    641: [([(x, y) for x in (59, 60, 61) for y in (14, 15, 16)] + [(x, 13) for x in range(60, 65)] + [(60, y) for y in (10, 11, 12)],
           [(x, 17) for x in (59, 60, 61)], (58, 21), (60, 1))],
    681: [([(x, 28) for x in range(35, 44)] + [(x, y) for x in range(35, 39) for y in range(23, 28)], [(x, 27) for x in range(35, 39)], (32, 31), (37, 20))],
    806: [([(x, 40) for x in (27, 28)] + [(x, y) for x in (27, 28) for y in range(41, 48)], [(x, 38) for x in range(25, 30)], (27, 30), (27, 47))],       # what they say when you've come down from Giratina
    # Chapter 19 (story_reboot_ch19.py): the foot of the road, Hollis's stair, and the plaza's two ways in
    893: [([(51, y) for y in (48, 49, 50)] + [(50, 47), (52, 47), (54, 47), (50, 48), (50, 49), (52, 48), (52, 49)] + [(x, 49) for x in range(51, 59)] + [(x, 50) for x in range(52, 60)],
           [(51, 50), (53, 50), (52, 49), (52, 51)], (52, 50), (51, 20)),
          ([(51, y) for y in (13, 14, 15, 16)] + [(49, 14), (44, 15), (45, 15), (46, 15)], [(x, 16) for x in range(48, 56)], (51, 20), (51, 8))],
    495: [([(x, y) for x in (23, 24, 25, 26, 27) for y in (17, 18, 19, 20, 21)] + [(23, y) for y in (14, 15, 16)], [(x, 20) for x in (23, 24, 25, 26, 27)] + [(22, 14)], s, (25, 14)) for s in ((24, 37), (2, 20))] +
         [([(25, 17)], [(x, 17) for x in (23, 24, 25, 26, 27)] + [(22, 14)], s, (25, 14)) for s in ((24, 37), (2, 20))],
}


def squares(mids):
    """Are they still walkable on the built map? For whoever redraws it. The scenes' own people don't count: they walk through things."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    import reach
    import render
    import rmarshal
    ts, bad = render.tilesets(), 0
    for mid in mids:
        m = rmarshal.load_file('../maps_out/Data/Map%03d.rxdata' % mid)
        V = reach.MapView(mid, m, ts[m.tileset_id])
        wrong = []
        for need, strip, start, goal in SQUARES[mid]:
            def walk(shut):
                seen, todo = {start}, [start]
                while todo:
                    for n in V.steps(*todo.pop()):
                        if n not in seen and n not in shut and (V.ok(n[0], n[1], 0, True) or not V.water(*n)): seen.add(n); todo.append(n)
                return seen
            out = sorted(c for c in set(need) if not V.ok(c[0], c[1], 0, True))
            wrong += (['nobody can stand on %s' % out] if out else []) + ([] if goal in walk(()) else ['no way from %s to %s' % (start, goal)]) + \
                (['there is a way past the trigger at %s' % (strip,)] if goal in walk(set(strip)) else [])
        if mid == 681:                                                    # the fall that runs upward is the map's own: an autotile called "Waterfall"
            names = ts[m.tileset_id]['autotile_names']
            fall = sum(1 for x in range(57, 67) for y in range(21, 29) if any('Waterfall' in names[int(t) // 48 - 1] for t in V.L[:, y, x] if 48 <= t < 384))
            wrong += [] if fall >= 30 else ['only %d squares of waterfall between columns 57 and 66' % fall]
        bad += len(wrong)
        print('%d %s' % (mid, '; '.join(wrong) if wrong else 'ok: %d squares, and no way past the trigger' % len({c for t in SQUARES[mid] for c in t[0]})))
    return bad


def main():
    for mid, make in sorted(MAPS.items()): SL.patch(spec_of(mid), mid, make(), tag=TAG)
    print('story_zzz_sightings: 4 sightings, the boardwalk and Lake Sallow on %s' % ', '.join(map(str, sorted(MAPS))))


if __name__ == '__main__':
    if '--squares' in sys.argv:
        bad = squares([int(a) for a in sys.argv[2:]] or sorted(SQUARES))
        print('sightings --squares: %s' % ('FAIL (%d)' % bad if bad else 'ok'))
        sys.exit(1 if bad else 0)
    main()
