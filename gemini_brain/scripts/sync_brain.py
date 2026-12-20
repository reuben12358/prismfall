#!/usr/bin/env python3
"""Compatibility shim forwarding to check_brain.py."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_brain

if __name__ == "__main__":
    sys.exit(check_brain.main())
