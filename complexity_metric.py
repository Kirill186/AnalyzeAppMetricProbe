"""Complexity probe. Ring links: typing_metric and maintainability_metric.

EXPECTED[radon-cc]: choose_path has high cyclomatic complexity.
EXPECTED[radon-cc]: branch_score has medium cyclomatic complexity.
"""

import typing_metric
import maintainability_metric

MARKER = "complexity"


def ring_link() -> str:
    return typing_metric.MARKER + maintainability_metric.MARKER


def choose_path(code: str, wind: int, clouds: int, mirror: bool) -> str:
    if code == "north" and wind > 5:
        return "north-east"
    if code == "north" and clouds > 7:
        return "hidden-north"
    if code == "east" and mirror:
        return "west-reflection"
    if code == "east" and clouds > 8:
        return "dim-east"
    if code == "south" and wind > 9 and clouds > 9:
        return "storm-south"
    if code == "south" and mirror:
        return "mirror-south"
    if code == "west" and wind == 0:
        return "still-west"
    if code == "west" and wind == 1:
        return "one-west"
    if code == "west" and wind == 2:
        return "two-west"
    if code == "orbit" and clouds < 1:
        return "clear-orbit"
    if code == "orbit" and clouds < 3:
        return "gray-orbit"
    if wind > clouds:
        return "wind"
    if clouds > wind:
        return "clouds"
    return "center"


def branch_score(a: bool, b: bool, c: bool, d: bool) -> int:
    score = 0
    if a:
        score += 1
    if b:
        score += 2
    if c:
        score += 3
    if d:
        score += 4
    if a and b:
        score += 5
    if c or d:
        score += 6
    return score