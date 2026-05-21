"""Intentional Vulture dead-code probe.

EXPECTED[vulture]: unreachable code after return.
EXPECTED[vulture]: unused function and unused variable findings.
"""

UNUSED_CONSTANT = "vulture should report this"


def used_shell() -> str:
    return "alive"
    shadow = "unreachable"
    return shadow


def unused_helper_for_vulture() -> str:
    message = "never called"
    return message


class UnusedPainter:
    def paint(self) -> str:
        return "unused"
