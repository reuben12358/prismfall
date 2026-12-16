#!/usr/bin/env python3
"""story_union_hall: Brassfall's Union Hall (story/24_SCRIPT_CH5.md "596 - Brassfall Union Hall") on its own room
(596, layouts/story_places.py). A STORY LAYER. Gemini's Brassfall (590, act1_frontier_routes.py) had the hall as a
sign on a wall and its boiler beat out on the terrace; now:
  590 "Brassfall Union Hall Door"  the door: in to 596
  590 "Union Steam Boiler"         the terrace boiler is scenery (Gemini's own line); the satchel beat is inside
  590 "Union Steward Gunnhild"     her second line points into the hall
  596 "Union Steam Boiler"         the hall's boiler: with the ICE-BOUND SATCHEL, the script's beat (the satchel thaws,
                                   HEAT CONTRACT (DRAFT), Gunnhild in from the street reading over your shoulder: seven lines)
Run after act1_frontier_routes.py / story_places.py:
    python3 -I layouts/story_union_hall.py && python3 -I build.py 590 596 --no-preview"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import N, S, IF, MV, page, ev
import storylayer as SL

TAG = 'unionhall'
F590, F596 = '590_brassfall.yaml', '596_brassfall_union_hall.yaml'
G = 'Union Steward Gunnhild'
HALL_G = 'Gunnhild (hall)'


def at(e, x, y): e['at'] = [x, y]; return e


BOILER = [IF('pfm_has?(:ICEBOUNDSATCHEL) == true && pfm_has?(:HEATCONTRACT) != true', [
    # BOILER (action with ICE-BOUND SATCHEL): You prop the satchel against the boiler. It drips for a long time.
    MV('player', ['turn_up']), S('pbSEPlay("GUI storage put down", 70, 80)'),
    "You prop the satchel against the boiler. It drips for a long time.",
    S('4.times { pbSEPlay("Anim/Water1", 30, 150); pbWait(0.7) }'),
    S('pfm_take(:ICEBOUNDSATCHEL)\npfm_item(:HEATCONTRACT, 1, "HEAT CONTRACT (DRAFT)")'),
    '"MERIDIAN CONCORD — HEAT SUPPLY CONTRACT 7-B (DRAFT). Party B: the Dominion of Ashkaar. Terms identical to Contract 7 (Isenmar)."',
    'In the margin, in pencil: "Don\'t let the Thane see B."',
    # Gunnhild, in from the street, reading over your shoulder
    S('pbSEPlay("Door enter", 70, 100)'),
    MV(HALL_G, [{'graphic': ['NPC 21', 0, 8, 0]}, {'opacity': 255}, 'through_on', 'up', 'up', 'up', 'up', 'up',
                'right', 'right', 'right', 'turn_right']),
    N(G, "(reading over your shoulder) Contract Seven. That's ours."),
    N(G, "That's what keeps Rimeholt's children warm."),
    N(G, "And this is the same contract. Word for word. For Ashkaar."),
    N(G, "They're selling the same fire to both of them."),
    N(G, "Keep that."),
    N(G, "Don't show it to an Isenmar man with a drink in him."),
    N(G, "Or an Ashkaar man with a sword. Or anybody, really."),
    MV(HALL_G, ['left', 'left', 'left', 'down', 'down', 'down', 'down', 'down', {'opacity': 0}]),
    S('pbSEPlay("Door exit", 70, 100)')], [
    "A boiler that heats the whole hall and most of the street."])]


def main():
    print('map 596: %d events' % SL.patch(F596, 596, [
        at(ev('Union Steam Boiler', page(BOILER)), 12, 3),
        at(ev(HALL_G, page([], through=True)), 8, 9)], None, TAG))
    print('map 590: door (%d)' % SL.set_pages(F590, 590, 'Brassfall Union Hall Door', [
        page([S('pbSEPlay("Door enter", 80, 100)'), {'transfer': {'map': 596, 'x': 8, 'y': 9, 'dir': 'up'}}])], TAG))
    print('map 590: terrace boiler (%d)' % SL.set_pages(F590, 590, 'Union Steam Boiler', [
        page(["A massive cast-iron union boiler heating the whole upper terrace. Snow melts three feet back from its firebox."])], TAG))
    print('map 590: Gunnhild (%d)' % SL.set_pages(F590, 590, G, [page([
        "Union Steward Gunnhild: Directorate vouchers are only good at their commissary, and it doesn't sell boots that last an Isenmar winter.",
        "Union Steward Gunnhild: If you haul anything strange off the sled road, bring it in to the boiler in our Union Hall."],
        'NPC 21', 'right')], TAG))


if __name__ == '__main__':
    main()
