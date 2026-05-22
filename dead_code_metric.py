"""Dead-code probe. Ring links: maintainability_metric and duplication_metric.

EXPECTED[vulture]: unreachable code after return.
EXPECTED[vulture]: three unreachable-code findings, all from this file.
"""

import maintainability_metric
import duplication_metric

MARKER = "dead-code"
UNUSED_CONSTANT = "reported by vulture at lower confidence if settings change"


def ring_link() -> str:
    return maintainability_metric.MARKER + duplication_metric.MARKER


def live_marker() -> str:
    return "alive"
    shadow = "unreachable"
    return shadow


def stale_marker() -> str:
    return "stale"
    stale_shadow = "unreachable"
    return stale_shadow


def retired_marker() -> str:
    return "retired"
    retired_shadow = "unreachable"
    return retired_shadow
