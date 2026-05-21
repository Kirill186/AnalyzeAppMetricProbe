"""Intentional Ruff violations.

EXPECTED[ruff]: F401 unused imports below.
EXPECTED[ruff]: I001 imports are intentionally unsorted.
EXPECTED[ruff]: F821 undefined name in `broken_marker`.
EXPECTED[ruff]: E722 bare except in `swallow_everything`.
"""

import json
import os
import sys
from math import sqrt
from pathlib import Path


def broken_marker() -> str:
    return missing_marker_name


def swallow_everything(value: object) -> object:
    try:
        return int(value) / 0
    except:
        return None
