"""Story reboot Rev 2.1: events on the maps Gemini wired for the reboot (Claude, 2026-12-15).

1. Saltmere's harbour (146). Gemini placed four events by hand in the spec: the two breakwater tide benches and the two
   tiles of the sea-cave mouth. The mouth's scripts had lost `$game_temp` and `$game_player`
   (`.player_new_map_id = 149`, `pbMoveRoute(, ...)`), so touching it would have crashed the game. Same names, same
   tiles, same lines. The mouth now uses the build's own transfer command; the benches call `pf_tide_wait`. Both are
   in plugins/Prismfall Core/051_Tide.rb.

2. The Iron Road's west crossings open with the 7th badge (Brann, Gym 7):
   - Candle Down's east exit onto the new Ore-Bridge (602 -> 635);
   - the Leach ford from Wormwood Lea onto the Ironway (634 -> 661).

   The ford was open from Chapter 6, so a player could walk Wormwood Lea -> the Ironway -> the Ashmarch -> Cindervault
   and take Brann before Corvin. The bridge would have opened the same skip from Candle Down in Chapter 5. Coming back
   west (the Ironway -> the bridge or the ford) stays open. No scene in the current story uses the Ironway before 7
   badges.

3. The deep pool (155): Gemini's Kingler marker becomes side quest #11's boss, the Old Claw
   (plugins/Prismfall Bosses/118_Boss_SaltmereKingler.rb): 2 bars, level 25 (the cap), catchable.

Events are replaced by name (storylayer.patch), so a regenerated spec gets them back on the next run. Re-runnable.

    python3 -I layouts/story_reboot_links.py && python3 -I build.py 146 155 602 634 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'reboot_links'
BADGES = 7
BACK = {'script': 'pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)'}


def touch(name, at, cond, go, refuse):
    return {'type': 'event', 'name': name, 'at': list(at),
            'pages': [{'trigger': 'touch', 'through': True,
                       'commands': [{'if': cond, 'then': [{'se': 'Door exit'}, {'transfer': go}],
                                     'else': list(refuse) + [BACK]}]}]}


def bench(name, at):
    return {'type': 'event', 'name': name, 'at': list(at),
            'pages': [{'trigger': 'action', 'through': False, 'commands': [{'script': 'pf_tide_wait'}]}]}


def harbour():
    tide_in = 'The tide is in — cold seawater fills the sea-cave mouth. Maybe waiting on the breakwater bench will let it go out.'
    return [
        bench('Breakwater Tide Bench W', (45, 60)),
        bench('Breakwater Tide Bench E', (72, 60)),
        touch('Saltmere Sea-Cave Mouth W', (53, 60), 'pf_tide_low?',
              {'map': 149, 'x': 17, 'y': 29, 'dir': 'up'}, [tide_in]),
        touch('Saltmere Sea-Cave Mouth E', (54, 60), 'pf_tide_low?',
              {'map': 149, 'x': 18, 'y': 29, 'dir': 'up'}, [tide_in]),
    ]


GATE = '$player.badge_count >= %d' % BADGES


def deep_pool():
    """Side quest #11: the Old Claw (plugins/Prismfall Bosses/118_Boss_SaltmereKingler.rb), on Gemini's marker tile.
    A win or a catch sets self switch A and it's gone; a loss ends the event before that (049_BlackoutEndsEvent.rb)."""
    return [{'type': 'event', 'name': 'Deep Pool Boss Spot (Kingler)', 'at': [14, 14], 'pages': [
        {'graphic': {'sprite': 'Followers/KINGLER', 'dir': 'down'}, 'move': 'fixed', 'trigger': 'action',
         'commands': [
             {'script': 'Pokemon.play_cry(:KINGLER) rescue nil'},
             'Huge claw-marks score the wet basalt islet. A giant territorial Kingler guards this deep tide pool!',
             {'boss': {'id': 'SALTMERE_KINGLER', 'species': 'KINGLER', 'level': 25, 'field': 'CAVE'}},
             {'selfswitch': ['A', True]}]},
        {'cond': {'self': 'A'}, 'commands': []}]}]


def candle_down():
    shut = ("Ore-Bridge Toll-Keeper: The Ore-Bridge carries Ironreach's ore, not sightseers. Ashkaar opens the Leach "
            "crossings to trainers with seven badges. Come back when you've earned Cindervault's.")
    return [touch('East to Ironway Ore-Bridge %d' % n, (109, 28 + n), GATE,
                  {'map': 635, 'x': 1, 'y': 15, 'dir': 'right'}, [shut]) for n in (1, 2)]


def wormwood_lea():
    shut = ("Truce Post Warden: The ford's Ashkaar's to open, and they open it to trainers with seven badges. "
            "Come back when you've earned Cindervault's.")
    return [touch('East to The Ironway %d' % n, (75, 17 + n), GATE,
                  {'map': 661, 'x': 2, 'y': 40, 'dir': 'right'}, [shut]) for n in range(1, 6)]


def main():
    SL.patch('146_saltmere_harbour.yaml', 146, harbour(), tag=TAG)
    SL.patch('602_candle_down.yaml', 602, candle_down(), tag=TAG)
    SL.patch('634_wormwood_lea.yaml', 634, wormwood_lea(), tag=TAG)
    SL.patch('155_saltmere_tidal_cave_b1f.yaml', 155, deep_pool(), tag=TAG)
    print('story_reboot_links: 146 (tide), 155 (the Old Claw), 602 and 634 (the Iron Road from 7 badges)')


if __name__ == '__main__':
    main()
