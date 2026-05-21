"""Intentional mypy violations.

EXPECTED[mypy]: return-value because `parse_brightness` returns str instead of int.
EXPECTED[mypy]: assignment because `levels` is declared as list[int] but receives str.
EXPECTED[mypy]: arg-type because `expects_number` is called with str.
"""


def parse_brightness(raw: str) -> int:
    return raw.upper()


def expects_number(value: int) -> int:
    return value + 1


def confuse_types() -> list[int]:
    levels: list[int] = [1, 2, 3]
    levels.append("hot")
    expects_number("not-a-number")
    return levels
