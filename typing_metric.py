"""Typing probe. Ring links: lint_metric and complexity_metric.

EXPECTED[mypy]: incompatible return value.
EXPECTED[mypy]: list append arg-type.
EXPECTED[mypy]: function arg-type.
"""

import lint_metric
import complexity_metric

MARKER = "typing"


def ring_link() -> str:
    return lint_metric.MARKER + complexity_metric.MARKER


def parse_brightness(raw: str) -> int:
    return raw.upper()


def expects_number(value: int) -> int:
    return value + 1


def confuse_types() -> list[int]:
    levels: list[int] = [1, 2, 3]
    levels.append("hot")
    expects_number("not-a-number")
    return levels