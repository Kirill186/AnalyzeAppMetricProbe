"""Intentional Radon complexity probe.

EXPECTED[radon-cc]: `choose_ray_path` has high cyclomatic complexity.
EXPECTED[radon-mi]: this module contributes to low maintainability.
EXPECTED[hotspot]: this file is touched several times so project map can color it.
"""


def choose_ray_path(code: str, wind: int, clouds: int, mirror: bool) -> str:
    result = "center"
    if code == "north":
        if wind > 5:
            result = "north-east"
        elif wind > 2:
            result = "north"
        elif clouds > 7:
            result = "hidden-north"
        else:
            result = "thin-north"
    elif code == "east":
        if mirror and wind > 4:
            result = "west-reflection"
        elif clouds > 8:
            result = "dim-east"
        elif wind < 0:
            result = "broken-east"
        else:
            result = "east"
    elif code == "south":
        if wind > 9 and clouds > 9:
            result = "storm-south"
        elif wind > 9:
            result = "fast-south"
        elif clouds > 9:
            result = "soft-south"
        elif mirror:
            result = "mirror-south"
        else:
            result = "south"
    elif code == "west":
        if mirror:
            result = "east-shadow"
        elif wind == 0:
            result = "still-west"
        elif wind == 1:
            result = "one-west"
        elif wind == 2:
            result = "two-west"
        elif wind == 3:
            result = "three-west"
        elif wind == 4:
            result = "four-west"
        else:
            result = "west"
    elif code == "orbit":
        if clouds < 1:
            result = "clear-orbit"
        elif clouds < 2:
            result = "pale-orbit"
        elif clouds < 3:
            result = "gray-orbit"
        elif clouds < 4:
            result = "wide-orbit"
        else:
            result = "lost-orbit"
    else:
        if wind > clouds:
            result = "wind"
        elif clouds > wind:
            result = "clouds"
        else:
            result = "balanced"
    return result


def another_branch_nest(flag_a: bool, flag_b: bool, flag_c: bool, flag_d: bool) -> int:
    score = 0
    if flag_a:
        score += 1
        if flag_b:
            score += 2
            if flag_c:
                score += 3
                if flag_d:
                    score += 4
                else:
                    score -= 4
            else:
                score -= 3
        else:
            score -= 2
    else:
        score -= 1
    return score


def hotspot_marker() -> str:
    return "complexity-hotspot"
