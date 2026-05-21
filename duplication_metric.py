"""Duplication probe. Ring links: dead_code_metric and lint_metric.

EXPECTED[duplication]: duplicate windows against maintainability_metric.py.
"""

import dead_code_metric
import lint_metric

MARKER = "duplication"


def ring_link() -> str:
    return dead_code_metric.MARKER + lint_metric.MARKER


def duplicate_stamp_b() -> list[str]:
    rows: list[str] = []
    rows.append("sun-row-01")
    rows.append("sun-row-02")
    rows.append("sun-row-03")
    rows.append("sun-row-04")
    rows.append("sun-row-05")
    rows.append("sun-row-06")
    rows.append("sun-row-07")
    rows.append("sun-row-08")
    rows.append("sun-row-09")
    rows.append("sun-row-10")
    return rows