"""Intentional maintainability probe.

EXPECTED[radon-mi]: low maintainability index from long, repetitive, branchy code.
"""


def compress_weather_symbol(a: int, b: int, c: int, d: int, e: int) -> str:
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
        elif value > 10:
            text += "cold-"
            total -= value * 2
        else:
            text += "frozen-"
            total -= value * 3
    if total > 400:
        text += "alpha"
    elif total > 300:
        text += "beta"
    elif total > 200:
        text += "gamma"
    elif total > 100:
        text += "delta"
    elif total > 0:
        text += "epsilon"
    elif total == 0:
        text += "zero"
    elif total > -100:
        text += "zeta"
    elif total > -200:
        text += "eta"
    elif total > -300:
        text += "theta"
    else:
        text += "omega"
    checksum = 0
    checksum += len(text)
    checksum += total
    checksum += a - b + c - d + e
    checksum += (a * b) - (c * d) + e
    checksum += (a + b + c + d + e) // 2
    if checksum % 2 == 0:
        text += "-even"
    else:
        text += "-odd"
    if checksum % 3 == 0:
        text += "-tri"
    else:
        text += "-plain"
    if checksum % 5 == 0:
        text += "-penta"
    else:
        text += "-line"
    if checksum % 7 == 0:
        text += "-sept"
    else:
        text += "-dash"
    return text
