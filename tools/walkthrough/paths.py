"""Shared portable path resolution for Prismfall walkthrough scripts."""
import os

ROOT = os.path.abspath(os.environ.get(
    'PRISMFALL_ROOT',
    os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'),
))
BASE_PBS = os.environ.get('PRISMFALL_BASE_PBS', '/home/antigravity/pf_engine_run/game/PBS')
WT_TMP = os.environ.get('WT_TMP', '/tmp/wt')
os.makedirs(WT_TMP, exist_ok=True)


def repo(*parts):
    return os.path.join(ROOT, *parts)


def base_pbs(*parts):
    return os.path.join(BASE_PBS, *parts)


def tmp(*parts):
    return os.path.join(WT_TMP, *parts)
