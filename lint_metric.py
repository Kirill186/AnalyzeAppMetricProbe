"""Lint probe. Ring links: typing_metric and duplication_metric.

EXPECTED[ruff]: E722 bare except.
EXPECTED[ruff]: E711 comparison to None.
EXPECTED[ruff]: E712 comparison to True.
"""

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


def compare_with_none(value: object) -> bool:
    return value == None


def compare_with_true(flag: bool) -> bool:
    return flag == True
