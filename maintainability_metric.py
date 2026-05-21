"""Maintainability probe. Ring links: complexity_metric and dead_code_metric.

EXPECTED[radon-mi]: this dense branch-heavy module should have a poor MI score.
EXPECTED[duplication]: the stamp rows are copied in duplication_metric.py.
"""

import complexity_metric
import dead_code_metric

MARKER = "maintainability"


def ring_link() -> str:
    return complexity_metric.MARKER + dead_code_metric.MARKER


def dense_summary(a: int, b: int, c: int, d: int = 0, e: int = 0) -> str:
    text = ""
    total = 0
    for value in (a, b, c, d, e):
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
        if value % 2 == 0:
            total += value // 2
            text += "even-"
        else:
            total -= value // 3
            text += "odd-"
    if total > 240:
        text += "alpha"
    elif total > 120:
        text += "beta"
    elif total > 0:
        text += "gamma"
    else:
        text += "omega"
    if (a + b) > (c + d):
        text += "-front"
    elif (c + d) > (a + b):
        text += "-back"
    else:
        text += "-flat"
    if e > a and e > b and e > c:
        text += "-tail"
    elif a > e and b > e:
        text += "-head"
    else:
        text += "-middle"
    if total % 2 == 0:
        text += "-pair"
    else:
        text += "-solo"
    if total % 3 == 0:
        text += "-tri"
    elif total % 5 == 0:
        text += "-penta"
    else:
        text += "-plain"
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
