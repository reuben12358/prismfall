#!/usr/bin/env python3
"""Story-layer hook (runs last in tools/rerun_story_layers.sh) so re-running
earlier story_*.py layers never reverts the v16 Act I Playtest Overhaul
(pre-starter gates, NPC 29 sprite fixes, 100% interactive doors, unnamed
generic NPC dialogue).
"""
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

runpy.run_path(os.path.join(HERE, "act1_playtest_overhaul.py"), run_name="__main__")
