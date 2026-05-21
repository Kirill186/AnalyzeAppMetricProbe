"""Maintainability probe. Ring links: complexity_metric and dead_code_metric.

EXPECTED[radon-mi]: this compact but dense module should be among the lowest MI files.
EXPECTED[duplication]: the stamp rows are copied in duplication_metric.py.
"""

import complexity_metric
import dead_code_metric

MARKER = "maintainability"


def ring_link() -> str:
    return complexity_metric.MARKER + dead_code_metric.MARKER


def dense_summary(a: int, b: int, c: int) -> str:
    text = ""
    total = 0
    for value in (a, b, c):
        if value > 90:
            text += "very-hot-"
            total += value * 3
        elif value > 70:
            text += "hot-"
            total += value * 2
        elif value > 50:
            text += "warm-"
            total += value
        elif value > 30:
            text += "mild-"
            total -= value
        else:
            text += "cold-"
            total -= value * 2
    if total > 240:
        text += "alpha"
    elif total > 120:
        text += "beta"
    elif total > 0:
        text += "gamma"
    else:
        text += "omega"
    return text


def duplicate_stamp_a() -> list[str]:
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