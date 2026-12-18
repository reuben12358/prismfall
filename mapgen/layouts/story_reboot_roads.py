"""Story reboot, Acts II-III: the doors on the reboot's road that the old story keeps shut (Claude, 2026-12-17).

Each of these opens on an old step variable, which a reboot save never moves, so the reboot's chapter could not be
finished. On a reboot save 053_StoryReboot.rb takes the old door out and the "RB ..." one below stands on its tile,
keyed to the reboot's own step:

  612  the Mainline's station plaza: its south edge is the way back to Lumen (the old way back cannot be reached)
  200  the Dig's door, Gym 5 (old: CH6_STEP 4)                            -> RB_CH5_STEP 2 (the Mural Gallery done)
  240  the Foundry's doors, Gym 7 (old: :gym7_open or CH8_STEP 5)         -> RB_CH7_STEP 1 (Daro seen off)
  260  the Pit's door, Gym 8 (old: locked until S122 CH9_K4_DONE)         -> RB_CH8_STEP 1 (Hollis seen off)
  340  the South Coachway, the road to Act IV (old: a wordless bump until STORY_CHAPTER 14)  -> says why it is shut
  340  the Mind Hall's door, Gym 12 (old: CH13_STEP 4)                    -> open
  206  the Mural Gallery's doors (old: shut until STORY_CHAPTER 7; Chapter 5's second scene is inside)   -> open
  620  the Ossuary's door on the Marrow Road (old: CH6_STEP 6)            -> RB_CH5_STEP 3 (Sahar's seal)
  633  the Gutterfall lift down to Mirefen (old: from chapter 7 it plays the old arrival and sets CH7_STEP)   -> open
  300  Rimeholt's Lake Hall door, the way into Gym 10 (old: CH11_STEP 3)  -> RB_CH10_STEP 1 (the standoff settled)

The transfers and the shut lines are the old doors' own.

    python3 -I layouts/story_reboot_roads.py && python3 -I build.py 612 200 240 260 340 206 620 633 300 --no-preview
"""
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_act1_walk import spec_events
from story_reboot_ch1 import page, ev

TAG = 'reboot_roads'


def old(spec, mid, pred):
    return [copy.deepcopy(e) for e in spec_events(spec, mid) if pred(e.get('name', ''))]


def door(e, name, shut, opens, cond=None):
    """the old door's tile: `shut` until `cond`, then `opens` (no cond: open from the start)"""
    pages = [page(opens, trigger='touch', through=True)] if not cond else \
        [page(shut, trigger='touch', through=True), page(opens, cond=cond, trigger='touch', through=True)]
    return ev(name, e['at'], *pages)


def mural_doors():
    out = []
    for i, e in enumerate(old('206_electors_palace_hall.yaml', 206, lambda n: n.strip() == 'West to Mural Gallery')):
        out.append(door(e, 'RB Mural Gallery door %d' % (i + 1), None, e['pages'][1]['commands']))
    return out


def ossuary_door():
    e = old('620_the_marrow_road.yaml', 620, lambda n: n == 'To Ossuary of Dunes (624)')[0]
    return [door(e, 'RB Ossuary door', e['pages'][0]['commands'], e['pages'][1]['commands'], {'var': ['RB_CH5_STEP', 3]})]


def gutterfall_lift():
    out = []
    for e in old('633_the_gutterfall.yaml', 633, lambda n: n.startswith('Gutterfall Lift Down to Mirefen')):
        out.append(door(e, 'RB ' + e['name'], None, e['pages'][1]['commands']))
    return out


def lake_hall():
    e = old('300_rimeholt_thanes_harbour.yaml', 300, lambda n: n == 'Rimeholt Lake Hall Door (310)')[0]
    c = e['pages'][0]['commands'][0]
    shut = [x for x in c['else'] if not (isinstance(x, dict) and 'if' in x)] + \
           ["Lake Hall Attendant: Not yet. The ice in the hall's still setting."]
    return [door(e, 'RB Lake Hall door', shut, c['then'], {'var': ['RB_CH10_STEP', 1]})]


def mainline_back():
    """612: the station plaza's south edge is the way back to Lumen (the old way back, the warps at y 63, lies on a
    strip the plaza cannot be reached from, or reach). You leave by walking into the edge and keeping at it for a
    moment (Reboot.pushing?), as at a map's edge; stepping onto the edge row, or walking along it, does nothing."""
    back = [{'if': '$game_player.direction == 2 && Prismfall::Reboot.pushing?(2)', 'then': [
        {'se': 'Door exit'}, {'tone': [-255, -255, -255, 0, 10]}, {'wait': 10},
        {'transfer': {'map': 180, 'x': 1, 'y': 34, 'dir': 'right'}}, {'tone': [0, 0, 0, 0, 10]}]}]
    return [ev('RB South to Lumen %d' % x, (x, 37), page(back, trigger='touch', through=True)) for x in (54, 55, 56)]


def dig_door():
    """200: the Dig's door opens on old CH6_STEP 4. The reboot's opens once the Mural Gallery is done (RB_CH5_STEP 2,
    when Gemini's gate one tile south lets you past); shut, it is the old door's bump."""
    e = old('200_duneholt_terrace_bazaar.yaml', 200, lambda n: n == 'The Dig (Duneholt Gym)')[0]
    c = e['pages'][0]['commands'][0]
    shut = [x for x in c['else'] if not isinstance(x, str)]
    return [door(e, 'RB The Dig door', shut, c['then'], {'var': ['RB_CH5_STEP', 2]})]


def foundry_doors():
    """240: the Foundry's doors open on the old story's :gym7_open or CH8_STEP 5. The reboot's open once Daro is seen
    off (RB_CH7_STEP 1); shut, they are the old doors' own bump and line."""
    out = []
    for e in old('240_cindervault_forge.yaml', 240, lambda n: n == 'To The Foundry (Gym 7)'):
        c = e['pages'][0]['commands'][0]
        out.append(door(e, 'RB Foundry door %d' % e['at'][0], c['else'], c['then'], {'var': ['RB_CH7_STEP', 1]}))
    return out


def pit_door():
    """260: the Pit's door is locked until old S122 CH9_K4_DONE (the Ironreach Open's final), with Kaito's note on it
    ("GONE TO THE CONCLAVE"). The reboot's opens once Hollis is seen off at the Pit Arch (RB_CH8_STEP 1, when Gemini's
    gate one tile south lets you past); shut, it is the old door's own bump, without the note."""
    e = old('260_ironreach.yaml', 260, lambda n: n == 'Ironreach Gym Door')[0]
    shut = [x for x in e['locked']['commands'] if not isinstance(x, str)]
    to = e['to']
    enter = [{'script': 'pbSEPlay("Door enter", 80, 100)'},
             {'script': 'pbFadeOutIn do\n  $game_temp.player_new_map_id = %d\n  $game_temp.player_new_x = %d\n'
                        '  $game_temp.player_new_y = %d\n  $game_temp.player_new_direction = 8\n  $scene.transfer_player\nend'
                        % (to['map'], to['x'], to['y'])}]
    return [door(e, 'RB The Pit door', shut, enter, {'var': ['RB_CH8_STEP', 1]})]


def south_coachway():
    """340: the way south out of Lucent, where Harlan sends you at the end of Act III ("south into Cragholm"). The old
    strips open at STORY_CHAPTER 14 and until then bump you back without a word, so the reboot's Act III ended at a
    silent wall. Until Act IV is built the reboot's strips say why the road is shut. Act IV's first layer gives them
    their open page (the old strips' transfer to 772) on its own step."""
    out = []
    for e in old('340_lucent_athenaeum_quarter.yaml', 340, lambda n: n.startswith('South Coachway to the Grave Road (Ch14)')):
        c = e['pages'][0]['commands'][0]
        shut = [x for x in c['else']] + [
            "Coachway Warden: Grave Road's shut, challenger. Mandate riders closed the Antumbra gates an hour ago.",
            "Coachway Warden: Nobody rides south to Cragholm till the Synod opens them again."]
        out.append(ev('RB ' + e['name'].replace(' (Ch14)', ''), e['at'], page(shut, trigger='touch', through=True),
                      # Gemini, 2026-12-17: Act IV is built (story_reboot_ch13.py) - open at STORY_CHAPTER 13, which
                      # the end of Act III sets (story_reboot_ch12.py, the Throne climax)
                      page(c['then'], cond={'var': ['STORY_CHAPTER', 13]}, trigger='touch', through=True)))
    return out


def mind_hall_door():
    """340: the Mind Hall's door turns you back until old CH13_STEP 4 ("see the Provost at her reading desk first").
    The reboot has no such scene: its door is open."""
    e = old('340_lucent_athenaeum_quarter.yaml', 340, lambda n: n == 'Lucent Gym Door (350)')[0]
    enter = [{'script': 'pbSEPlay("Door enter", 80, 100)'},
             {'script': 'pbFadeOutIn do\n  $game_temp.player_new_map_id = 350\n  $game_temp.player_new_x = 10\n'
                        '  $game_temp.player_new_y = 15\n  $game_temp.player_new_direction = 8\n  $scene.transfer_player\nend'}]
    return [door(e, 'RB Mind Hall door', None, enter)]


def main():
    SL.patch('340_lucent_athenaeum_quarter.yaml', 340, mind_hall_door() + south_coachway(), tag=TAG)
    SL.patch('260_ironreach.yaml', 260, pit_door(), tag=TAG)
    SL.patch('200_duneholt_terrace_bazaar.yaml', 200, dig_door(), tag=TAG)
    SL.patch('240_cindervault_forge.yaml', 240, foundry_doors(), tag=TAG)
    SL.patch('612_meridian_mainline.yaml', 612, mainline_back(), tag=TAG)
    SL.patch('206_electors_palace_hall.yaml', 206, mural_doors(), tag=TAG)
    SL.patch('620_the_marrow_road.yaml', 620, ossuary_door(), tag=TAG)
    SL.patch('633_the_gutterfall.yaml', 633, gutterfall_lift(), tag=TAG)
    SL.patch('300_rimeholt_thanes_harbour.yaml', 300, lake_hall(), tag=TAG)
    print('story_reboot_roads: 612, 200, 240, 260, 340, 206, 620, 633, 300 patched')


if __name__ == '__main__':
    main()
