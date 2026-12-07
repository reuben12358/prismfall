"""Staging for the later Trial quests on Gemini's maps (plugins/Prismfall Trials/123_Quests_Late.rb, 157_Talk_Late.rb).

  743 the Antumbra Threshold, "It Keeps the Rain In": Gemini's "Umbrella Hatenna" stood beside the man from the start
      and stayed after the quest gave the Hatenna away. It is in the umbrella until the scene lets it out (the quest
      flag :out), stands by the post while he talks, and is gone when it joins the player (quest done).

Re-runnable (tools/rerun_story_layers.sh runs every story_*.py). Gemini's layout is not touched: the pages are laid over
the event by name, tagged, like the chapter layers."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'trials_late'
FILES = {743: '743_antumbra_threshold.yaml'}

HATENNA_743 = [
    {'commands': []},
    {'graphic': {'sprite': 'Followers/HATENNA', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed',
     'commands': [{'comment': 'Condition: quest_flag(:AN_UMBRELLA, :out) && !quest_done(:AN_UMBRELLA)'},
                  {'se': 'Cries/HATENNA'}]},
]


def main():
    print('map 743: Umbrella Hatenna %d changed' % SL.set_pages(FILES[743], 743, 'Umbrella Hatenna', HATENNA_743, TAG))


if __name__ == '__main__':
    main()
