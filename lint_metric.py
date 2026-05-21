"""Lint probe. Ring links: typing_metric and duplication_metric.

EXPECTED[ruff]: F401 unused import.
EXPECTED[ruff]: E722 bare except.
"""

import os
import typing_metric
import duplication_metric

MARKER = "lint"
missing_marker_name = "defined so mypy leaves this file to the lint card"


def ring_link() -> str:
    return typing_metric.MARKER + duplication_metric.MARKER


def broken_marker() -> str:
    return missing_marker_name


def swallow_everything(value: str) -> object:
    try:
        return int(value) / 0
    except:
        return None
