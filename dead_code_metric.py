"""Dead-code probe. Ring links: maintainability_metric and duplication_metric.

EXPECTED[vulture]: unreachable code after return.
EXPECTED[vulture]: unused imports in this file and lint_metric may also appear in this card.
"""

import math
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
