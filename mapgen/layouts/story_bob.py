"""Bob of Lantern Isle (design/BOB.md; Reuben, 2026-12-11: a sidequest trainer named Bob with a SpongeBob-themed
crew, an Underwater-field fight, and a shop of water evolution items). Bob stands on an open, reachable tile of
Lantern Isle (658) picked from the built map; everything he says and does is in
plugins/Prismfall Trials/019_Trials_Bob.rb (Prismfall::Bob.talk). Re-runnable (tools/rerun_story_layers.sh).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

BOB = {'type': 'npc', 'name': 'Bob', 'at': [31, 28], 'sprite': 'trainer_SAILOR', 'dir': 'down',
       'commands': [{'script': 'Prismfall::Bob.talk'}]}

if __name__ == '__main__':
    SL.patch('658_lantern_isle.yaml', 658, [BOB], tag='bob')
    print('story_bob: Bob is on Lantern Isle')
